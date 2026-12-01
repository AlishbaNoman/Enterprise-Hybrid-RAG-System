
import json
import chromadb
from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load embedded chunks
chunks_path = BASE_DIR / "data" / "embedded_chunks.json"

with open(chunks_path, "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total chunks loaded:", len(chunks))

# Create persistent ChromaDB storage
db_path = BASE_DIR / "data" / "chroma_db"

client = chromadb.PersistentClient(path=str(db_path))

# Create or connect to collection
collection = client.get_or_create_collection(
    name="enterprise_rag",
    embedding_function=None
)

# Prepare data
ids = [str(chunk["chunk_id"]) for chunk in chunks]
documents = [chunk["text"] for chunk in chunks]
embeddings = [chunk["embedding"] for chunk in chunks]

metadatas = [
    {
        "source": chunk["source"],
        "chunk_id": chunk["chunk_id"]
    }
    for chunk in chunks
]

# Add only if collection is empty
if collection.count() == 0:
    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )
    print("Chunks successfully added to ChromaDB!")
else:
    print("Collection already contains data.")

print("Total records in ChromaDB:", collection.count())
