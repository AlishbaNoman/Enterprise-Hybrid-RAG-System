
import json
import re
from pathlib import Path
from rank_bm25 import BM25Okapi

# Find project root
BASE_DIR = Path(__file__).resolve().parents[2]

# Load document chunks
chunks_path = BASE_DIR / "data" / "chunks.json"

with open(chunks_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))
target = "LUMS/HR/07/24-001"

for chunk in chunks:
    if target.lower() in chunk["text"].lower():
        print("POLICY NUMBER FOUND!")
        print("Source:", chunk["source"])
        print("Chunk ID:", chunk["chunk_id"])

# Tokenization function
def tokenize(text):
    text = text.lower()
    tokens = re.findall(r"\b[\w./-]+\b", text)
    return tokens


# Tokenize all documents
tokenized_documents = [
    tokenize(chunk["text"])
    for chunk in chunks
]

# Create BM25 index
bm25 = BM25Okapi(tokenized_documents)

print("BM25 index created successfully!")


# User query
query = "LUMS/HR/07/24-001"

# Tokenize query
tokenized_query = tokenize(query)

# Calculate BM25 scores
scores = bm25.get_scores(tokenized_query)

# Get top 3 matching chunks
top_indices = scores.argsort()[::-1][:3]

print("\nUSER QUESTION:")
print(query)

print("\nBM25 SEARCH RESULTS:")

for rank, index in enumerate(top_indices, start=1):
    print(f"\nResult {rank}")
    print("Source:", chunks[index]["source"])
    print("BM25 Score:", scores[index])
    print("Text:")
    print(chunks[index]["text"])
    print("-" * 60)
