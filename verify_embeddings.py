import json

with open("data/embedded_chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

print("Total embedded chunks:", len(chunks))

# Check first chunk
first_chunk = chunks[0]

print("Chunk ID:", first_chunk["chunk_id"])
print("Source:", first_chunk["source"])
print("Embedding dimensions:", len(first_chunk["embedding"]))

print("First 5 embedding values:")
print(first_chunk["embedding"][:5])

# Check all embedding dimensions
all_valid = all(
    len(chunk["embedding"]) == 384
    for chunk in chunks
)

print("All embeddings valid:", all_valid)