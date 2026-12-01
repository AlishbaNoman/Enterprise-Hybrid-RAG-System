
import json
import re
from pathlib import Path

import chromadb
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer, CrossEncoder


# =====================================
# 1. PROJECT PATH
# =====================================

BASE_DIR = Path(__file__).resolve().parents[2]

chunks_path = BASE_DIR / "data" / "chunks.json"
db_path = BASE_DIR / "data" / "chroma_db"


# =====================================
# 2. LOAD DOCUMENT CHUNKS
# =====================================

with open(chunks_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))


# =====================================
# 3. LOAD MODELS
# =====================================

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


# =====================================
# 4. CONNECT TO CHROMADB
# =====================================

client = chromadb.PersistentClient(path=str(db_path))

collection = client.get_collection(
    name="enterprise_rag",
    embedding_function=None
)


# =====================================
# 5. TOKENIZATION
# =====================================

def tokenize(text):
    return re.findall(r"\b[\w./-]+\b", text.lower())


# =====================================
# 6. HYBRID SEARCH WITH METADATA FILTERING
# =====================================

def hybrid_search(query, top_k=5, source_filter=None):

    # A. FILTER DOCUMENTS

    if source_filter:

        filtered_chunks = [
            chunk for chunk in chunks
            if chunk["source"].lower() == source_filter.lower()
        ]

        if not filtered_chunks:
            raise ValueError(
                f"Document not found: {source_filter}"
            )

    else:
        filtered_chunks = chunks

    print("\nMETADATA FILTERING")
    print("Selected source:", source_filter or "All documents")
    print("Filtered chunks:", len(filtered_chunks))

    candidate_k = min(20, len(filtered_chunks))

    if candidate_k == 0:
        return []

    # B. VECTOR SEARCH

    query_embedding = model.encode(query).tolist()

    vector_results = collection.query(
        query_embeddings=[query_embedding],
        n_results=candidate_k,
        where={"source": source_filter} if source_filter else None
    )

    vector_ids = vector_results["ids"][0]

    # C. BM25 SEARCH ON FILTERED CHUNKS

    tokenized_documents = [
        tokenize(chunk["text"])
        for chunk in filtered_chunks
    ]

    bm25 = BM25Okapi(tokenized_documents)

    bm25_scores = bm25.get_scores(tokenize(query))

    bm25_indices = bm25_scores.argsort()[::-1][:candidate_k]

    # D. RECIPROCAL RANK FUSION

    rrf_scores = {}
    k = 60

    for rank, chunk_id in enumerate(vector_ids, start=1):
        rrf_scores[chunk_id] = (
            rrf_scores.get(chunk_id, 0) + 1 / (k + rank)
        )

    for rank, index in enumerate(bm25_indices, start=1):
        chunk_id = str(filtered_chunks[index]["chunk_id"])

        rrf_scores[chunk_id] = (
            rrf_scores.get(chunk_id, 0) + 1 / (k + rank)
        )

    # E. GET FILTERED CANDIDATES

    chunks_by_id = {
        str(chunk["chunk_id"]): chunk
        for chunk in filtered_chunks
    }

    ranked_results = sorted(
        rrf_scores.items(),
        key=lambda item: item[1],
        reverse=True
    )

    candidate_chunks = [
        chunks_by_id[chunk_id]
        for chunk_id, score in ranked_results[:candidate_k]
        if chunk_id in chunks_by_id
    ]

    # F. CROSS-ENCODER RERANKING

    pairs = [
        (query, chunk["text"])
        for chunk in candidate_chunks
    ]

    rerank_scores = reranker_model.predict(pairs)

    reranked_results = []

    for chunk, score in zip(candidate_chunks, rerank_scores):
        reranked_results.append({
            "chunk": chunk,
            "rerank_score": float(score)
        })

    reranked_results.sort(
        key=lambda item: item["rerank_score"],
        reverse=True
    )

    # G. DISPLAY RESULTS

    print("\nCROSS-ENCODER RERANKED RESULTS:")

    for rank, result in enumerate(reranked_results[:top_k], start=1):

        chunk = result["chunk"]

        print(f"\nResult {rank}")
        print("Chunk ID:", chunk["chunk_id"])
        print("Source:", chunk["source"])
        print("Rerank Score:", round(result["rerank_score"], 4))
        print("Text:")
        print(chunk["text"][:1000])
        print("-" * 60)

    return reranked_results[:top_k]


# =====================================
# 7. TEST METADATA FILTERING
# =====================================

if __name__ == "__main__":

    query = "How many casual leaves are employees entitled to?"

    print("\nUSER QUESTION:")
    print(query)

    results = hybrid_search(
        query=query,
        top_k=5,
        source_filter="LUMS_Leave_Policy.txt"
    )

    print("\nTotal results returned:", len(results))
