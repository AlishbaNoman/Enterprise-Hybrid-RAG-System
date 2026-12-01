import json

with open("data/chunks.json", "r", encoding="utf-8") as file:
    chunks = json.load(file)

lengths = [len(chunk["text"]) for chunk in chunks]

print("Total chunks:", len(chunks))
print("Average chunk length:", sum(lengths) / len(lengths))
print("Minimum chunk length:", min(lengths))
print("Maximum chunk length:", max(lengths))

empty_chunks = [c for c in chunks if not c["text"].strip()]

print("Empty chunks:", len(empty_chunks))

# Duplicate chunk detection

texts = [chunk["text"].strip() for chunk in chunks]

unique_texts = set(texts)

duplicate_count = len(texts) - len(unique_texts)

print("Unique chunks:", len(unique_texts))
print("Duplicate chunks:", duplicate_count)