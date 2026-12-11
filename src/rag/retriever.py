
import json
from pathlib import Path

import faiss
import numpy as np

from src.rag.document_loader import load_documents, split_documents
from src.rag.embeddings import (
    generate_embedding,
    generate_embeddings,
    EMBEDDING_DIMENSION,
)


INDEX_DIR = Path("vector_store")
INDEX_PATH = INDEX_DIR / "marketmind.index"
METADATA_PATH = INDEX_DIR / "metadata.json"


def build_vector_store():
    """Build and persist the FAISS index and chunk metadata."""

    documents = load_documents()
    chunks = split_documents(documents)

    if not chunks:
        raise ValueError("No document chunks found.")

    embeddings, processed_chunks = generate_embeddings(chunks)

    # Normalize vectors so inner product gives cosine similarity.
    faiss.normalize_L2(embeddings)

    index = faiss.IndexFlatIP(EMBEDDING_DIMENSION)
    index.add(embeddings)

    INDEX_DIR.mkdir(parents=True, exist_ok=True)

    faiss.write_index(index, str(INDEX_PATH))

    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(processed_chunks, file, indent=2, ensure_ascii=False)

    print(f"Vector store created with {index.ntotal} vectors.")


def load_vector_store():
    """Load the persisted FAISS index and metadata."""

    if not INDEX_PATH.exists() or not METADATA_PATH.exists():
        raise FileNotFoundError(
            "Vector store not found. Build it first."
        )

    index = faiss.read_index(str(INDEX_PATH))

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        metadata = json.load(file)

    if index.ntotal != len(metadata):
        raise ValueError("FAISS index and metadata are out of sync.")

    return index, metadata


def retrieve_documents(question: str,
    top_k: int = 3,
    min_similarity: float = 0.40):
    """Retrieve the most relevant chunks for a question."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be positive.")

    index, metadata = load_vector_store()

    query_vector = np.array(
        [generate_embedding(
            question,
            task_type="RETRIEVAL_QUERY",
        )],
        dtype="float32",
    )

    faiss.normalize_L2(query_vector)

    scores, indices = index.search(
        query_vector,
        min(top_k, index.ntotal),
    )

    results = []

    for score, idx in zip(scores[0], indices[0]):
        if idx == -1:
            continue

        if score < min_similarity:
            continue

        results.append({
            "content": metadata[idx]["content"],
            "source": metadata[idx]["source"],
            "chunk_index": metadata[idx]["chunk_index"],
            "similarity": float(score),
        })

    return results
