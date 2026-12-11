
from src.ai.router import classify_question
from src.ai.gemini_client import ask_marketmind
from src.rag.answer import ask_with_rag


def ask_assistant(question: str) -> dict:
    """Route and execute a MarketMind question."""

    routing = classify_question(question)
    route = routing["route"]

    result = {
        "question": question,
        "route": route,
        "reason": routing["reason"],
        "answer": None,
    }

    if route == "analytics":
        result["answer"] = ask_marketmind(question)

    elif route == "rag":
        result["answer"] = ask_with_rag(question)

    elif route == "both":
        analytics_answer = ask_marketmind(question)
        knowledge_answer = ask_with_rag(question)

        result["answer"] = (
            "## Business Analytics\n"
            + analytics_answer
            + "\n\n## Supporting Knowledge\n"
            + knowledge_answer
        )

    return result
