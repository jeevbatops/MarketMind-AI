
from src.agents.analyst_crew import run_data_analysis


analytics_data = {
    "total_product_revenue": 13591643.70,
    "total_orders": 99441,
    "late_delivery_rate_pct": 8.11,
    "late_orders": 7826,
    "eligible_delivered_orders": 96470,
    "average_delivery_days": 12.56,
    "average_estimated_delivery_days": 23.74,
}

result = run_data_analysis(
    question=(
        "Evaluate the e-commerce business performance, "
        "identify important operational risks and suggest improvements."
    ),
    analytics_data=analytics_data
)

print("\n========== DATA ANALYST REPORT ==========\n")
print(result)
