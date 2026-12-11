
from src.ai.graph import run_marketmind


questions = [
    "What is the total revenue?",
    "Explain how delivery performance is measured in this dataset.",
    "Analyze delivery performance and recommend improvements.",
]

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)

    result = run_marketmind(question)

    print("\nROUTE:", result.get("route"))
    print("EXECUTED:", result.get("executed_nodes"))
    print("STATUS:", result.get("execution_status"))
    print("TIMINGS:", result.get("execution_times"))

    print("\nANSWER:")
    print(result.get("answer"))

    if result.get("error"):
        print("\nERROR:", result["error"])
