
import chromadb
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

# Connect to existing ChromaDB
client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_collection(
    name="enterprise_rag",
    embedding_function=None
)

# User question
query = "How many annual leave days are employees entitled to?"

# Convert question into embedding
query_embedding = model.encode(query).tolist()

# Search ChromaDB
results = collection.query(
    query_embeddings=[query_embedding],
    n_results=3
)

# Display retrieved results
print("\nUSER QUESTION:")
print(query)

print("\nRETRIEVED CHUNKS:")

for i, document in enumerate(results["documents"][0]):
    print(f"\nResult {i+1}")
    print("Source:", results["metadatas"][0][i]["source"])
    print("Distance:", results["distances"][0][i])
    print("Text:")
    print(document)
    print("-" * 60)
