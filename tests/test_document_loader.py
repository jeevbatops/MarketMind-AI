
from pathlib import Path
from typing import Any


KNOWLEDGE_BASE_DIR = Path("knowledge_base")

SUPPORTED_EXTENSIONS = {".txt", ".md"}


def load_documents(
    directory: Path = KNOWLEDGE_BASE_DIR,
) -> list[dict[str, Any]]:
    """
    Load Markdown and text documents from the knowledge base.

    Each document contains:
    - content: original text
    - source: relative file path
    - filename: file name
    """

    documents = []

    if not directory.exists():
        raise FileNotFoundError(
            f"Knowledge base directory not found: {directory}"
        )

    for file_path in directory.rglob("*"):

        if not file_path.is_file():
            continue

        if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
            continue

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:
            continue

        documents.append({
            "content": content,
            "source": str(file_path),
            "filename": file_path.name,
        })

    return documents


def split_documents(
    documents: list[dict[str, Any]],
    chunk_size: int = 1000,
    chunk_overlap: int = 150,
) -> list[dict[str, Any]]:
    """
    Split documents into overlapping character-based chunks.

    Metadata is preserved for source attribution.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be non-negative and smaller than chunk_size."
        )

    chunks = []
    step = chunk_size - chunk_overlap

    for document in documents:
        content = document["content"]

        for start in range(0, len(content), step):
            chunk_text = content[start:start + chunk_size].strip()

            if not chunk_text:
                continue

            chunks.append({
                "content": chunk_text,
                "source": document["source"],
                "filename": document["filename"],
                "chunk_index": len(chunks),
            })

    return chunks
