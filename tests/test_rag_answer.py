
from src.rag.answer import ask_with_rag


questions = [
    "How is late delivery calculated?",
    "What is the difference between product revenue and payment value?",
    "Why should we be careful when joining order items and payments?"
]

for question in questions:

    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    answer = ask_with_rag(question)

    print("\nMARKETMIND AI:")
    print(answer)
