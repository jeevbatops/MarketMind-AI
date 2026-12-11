
from src.analytics.metrics import (
    get_monthly_revenue,
    get_monthly_orders,
    get_orders_by_status,
    get_revenue_by_state,
    get_revenue_by_seller,
    get_payment_method_analysis,
    get_top_products,
    get_delivery_performance,
    get_delivery_performance_by_state,
    get_delivery_vs_review_analysis
)

"""functions = {
    "Monthly Revenue": get_monthly_revenue,
    "Monthly Orders": get_monthly_orders,
    "Orders by Status": get_orders_by_status,
    "Revenue by State": get_revenue_by_state,
    "Revenue by Seller": get_revenue_by_seller,
    "Payment Analysis": get_payment_method_analysis,
    "Top Products": get_top_products
}

for name, function in functions.items():
    print(f"\n{'=' * 50}")
    print(name)
    print("=" * 50)

    result = function()
    print(result.head(10))
    print("Shape:", result.shape)
"""
print("\nDELIVERY PERFORMANCE")
print(get_delivery_performance())

print("\nDELIVERY PERFORMANCE BY STATE")
print(get_delivery_performance_by_state().head(10))

print("\nDELIVERY VS REVIEW ANALYSIS")
print(get_delivery_vs_review_analysis())