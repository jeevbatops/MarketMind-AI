
from src.ai.router import classify_question


questions = [
    "What is our total product revenue?",
    "How is average order value calculated?",
    "What is our late delivery rate and why is it calculated that way?",
    "Which product category generates the most revenue?",
    "Why can joining order items and payments inflate revenue?",
]

for question in questions:

    result = classify_question(question)

    print("\nQuestion:", question)
    print("Route:", result["route"])
    print("Reason:", result["reason"])
