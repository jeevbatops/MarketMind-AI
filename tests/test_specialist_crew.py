
from src.analytics.metrics import get_delivery_performance
from src.agents.analyst_crew import run_specialist_analysis

analytics_data = get_delivery_performance()

question = (
    "Analyze delivery performance, explain its relationship "
    "with customer satisfaction, and recommend improvements."
)

result = run_specialist_analysis(
    question=question,
    analytics_data=analytics_data
)

print("\n========== THREE-AGENT REPORT ==========\n")
print(result)
