
from src.ai.assistant import ask_assistant


questions = [
    "What is our total product revenue?",
    "How is average order value calculated?",
    "What is our late delivery rate and why is it calculated that way?",
]

for question in questions:

    response = ask_assistant(question)

    print("\n" + "=" * 70)
    print("QUESTION:", response["question"])
    print("ROUTE:", response["route"])
    print("=" * 70)
    print(response["answer"])
