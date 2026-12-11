
from src.insights.generator import generate_business_insights

insights = generate_business_insights()

print("\n" + "=" * 60)
print("MARKETMIND AI — BUSINESS INSIGHTS")
print("=" * 60)

for index, insight in enumerate(insights, start=1):
    print(f"\n{index}. {insight['title']}")
    print(insight["description"])

print("\n" + "=" * 60)
print(f"Total insights generated: {len(insights)}")
