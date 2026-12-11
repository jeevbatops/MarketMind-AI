
from src.rag.document_loader import (
    load_documents,
    split_documents,
)

from src.rag.embeddings import generate_embeddings


documents = load_documents()
chunks = split_documents(documents)

embeddings, processed_chunks = generate_embeddings(chunks)

print("\nEmbedding test successful!")

print("Number of chunks:", len(processed_chunks))
print("Embedding matrix shape:", embeddings.shape)
print("Vector dimensions:", len(embeddings[0]))

print("\nFirst vector sample:")
print(embeddings[0][:10])
