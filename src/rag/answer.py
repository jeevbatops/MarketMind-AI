
from src.rag.retriever import retrieve_documents
from src.ai.gemini_client import ask_gemini


def ask_with_rag(question: str,
    top_k: int = 3,
    return_trace: bool = False,) -> str:
    """
    Answer a knowledge-based question using retrieved documents.
    """

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    # Step 1: Retrieve relevant knowledge
    retrieved_docs = retrieve_documents(
        question,
        top_k=top_k,
    )

    if not retrieved_docs:
        return "I couldn't find relevant information in the knowledge base."

    # Step 2: Prepare context with source information
    context_parts = []

    for i, document in enumerate(retrieved_docs, start=1):
        context_parts.append(
            f"""
            DOCUMENT {i}
            Source: {document['source']}
            Similarity: {document['similarity']:.4f}

            Content:
            {document['content']}
            """
        )

    context = "\n\n".join(context_parts)

    # Step 3: Build grounded prompt
    prompt = f"""
You are MarketMind AI, an e-commerce business intelligence assistant.

Answer the user's question using the retrieved knowledge below.

RULES:
1. Use the retrieved documents as your source of truth.
2. Do not invent facts, figures, definitions, or business rules.
3. If the documents do not contain enough information, explicitly
   say that the knowledge base does not provide enough information.
4. Distinguish observed facts from interpretations.
5. Do not claim that correlation proves causation.
6. Include source filenames in your answer.
7. Do not treat similarity scores as evidence for business claims.

RETRIEVED KNOWLEDGE:
{context}

USER QUESTION:
{question}

Provide a clear, structured answer.
"""

    # Step 4: Generate grounded answer
    response = ask_gemini(prompt)

    if return_trace:
        return {
            "answer": response,
            "sources": [
                {
                    "filename": document["source"],
                    "chunk_index": document["chunk_index"],
                    "similarity": round(document["similarity"], 4),
                }
                for document in retrieved_docs
            ],
        }

    return response
