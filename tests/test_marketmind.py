
from src.ai.gemini_client import ask_marketmind

questions = [
    "Which three product categories generate the most revenue?",
    "Which Brazilian state generates the most product revenue?",
    "What is our average order value?",
    "How does delivery performance look?",
    "Do late deliveries have lower customer review scores?",
    "Which payment method is most popular?",
    "What are the monthly revenue trends?",
]

for question in questions:
    print("\n" + "=" * 70)
    print("USER:", question)
    print("=" * 70)

    answer = ask_marketmind(question)
    print("MARKETMIND AI:", answer)
