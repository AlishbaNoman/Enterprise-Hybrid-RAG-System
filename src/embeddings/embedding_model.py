import json
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Load chunks
with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))

# Extract text from chunks
texts = [chunk["text"] for chunk in chunks]

# Generate embeddings
embeddings = model.encode(
    texts,
    batch_size=32,
    show_progress_bar=True
)

# Attach embeddings to original chunks
for i, chunk in enumerate(chunks):
    chunk["embedding"] = embeddings[i].tolist()

# Save embedded chunks
with open("data/embedded_chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks, file, indent=4)

print("Total embeddings generated:", len(embeddings))
print("Embedding dimensions:", len(embeddings[0]))
print("Embeddings saved successfully!")