
from sentence_transformers import CrossEncoder

# Load the Cross-Encoder model
reranker_model = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def rerank_chunks(query, chunks, top_k=5):

    # Create question-document pairs
    pairs = [
        (query, chunk["text"])
        for chunk in chunks
    ]

    # Calculate relevance scores
    scores = reranker_model.predict(pairs)

    # Combine chunks with their scores
    ranked_results = sorted(
        zip(chunks, scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    # Return the highest-ranked chunks
    return [
        {
            "chunk": chunk,
            "rerank_score": float(score)
        }
        for chunk, score in ranked_results[:top_k]
    ]

# Sample question
query = "How many annual leave days are employees entitled to?"

# Sample document chunks
documents = [
    "Employees are entitled to 20 annual leave days per year.",
    "The information security policy explains password management.",
    "Employees must take at least 10 annual leave days every year."
]

# Create question-document pairs
pairs = [[query, document] for document in documents]

# Calculate relevance scores
scores = reranker_model.predict(pairs)
# Display results
for document, score in zip(documents, scores):
    print("\nDocument:", document)
    print("Relevance Score:", score)