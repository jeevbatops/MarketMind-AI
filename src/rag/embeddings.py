
import os
import time
import numpy as np

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=API_KEY)

EMBEDDING_MODEL = "gemini-embedding-001"
EMBEDDING_DIMENSION = 768


def generate_embedding(
    text: str,
    task_type: str = "RETRIEVAL_DOCUMENT",
) -> list[float]:
    """Generate an embedding vector for a single text."""

    if not text or not text.strip():
        raise ValueError("Cannot embed empty text.")

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(
            task_type=task_type,
            output_dimensionality=EMBEDDING_DIMENSION,
        ),
    )

    if not response.embeddings:
        raise RuntimeError("Gemini returned no embedding.")

    return response.embeddings[0].values


def generate_embeddings(
    chunks: list[dict],
    delay: float = 0.2,
) -> tuple[np.ndarray, list[dict]]:
    """
    Generate embeddings for document chunks.

    Returns:
        embeddings: NumPy matrix
        processed_chunks: Original chunks with metadata
    """

    vectors = []
    processed_chunks = []

    for index, chunk in enumerate(chunks):

        vector = generate_embedding(chunk["content"])

        vectors.append(vector)
        processed_chunks.append(chunk)

        print(
            f"Embedded chunk {index + 1}/{len(chunks)}"
        )

        if delay > 0 and index < len(chunks) - 1:
            time.sleep(delay)

    embedding_matrix = np.array(
        vectors,
        dtype="float32",
    )

    return embedding_matrix, processed_chunks
