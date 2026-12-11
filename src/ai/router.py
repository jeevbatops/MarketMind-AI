
import json

from src.ai.gemini_client import ask_gemini


ROUTING_PROMPT = """
You are the query router for MarketMind AI.

Classify the user's question into exactly one category:

1. analytics
   Questions requiring actual numerical business data,
   calculations, comparisons, rankings, or trends.

2. rag
   Questions asking about definitions, explanations,
   dataset structure, business rules, or methodology.

3. both
   Questions requiring actual business data AND an explanation
   of the definitions, methodology, or business context.

Return ONLY valid JSON in this format:

{
    "route": "analytics",
    "reason": "Short explanation"
}

Do not answer the user's question.
Do not invent information.

USER QUESTION:
"""


def classify_question(question: str) -> dict:
    """Classify a question into analytics, rag, or both."""

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    response = ask_gemini(
        ROUTING_PROMPT + question
    )

    try:
        result = json.loads(response)

        route = result.get("route")

        if route not in {"analytics", "rag", "both"}:
            raise ValueError("Invalid route returned by Gemini.")

        return result

    except json.JSONDecodeError as error:
        raise ValueError(
            f"Router returned invalid JSON: {response}"
        ) from error
