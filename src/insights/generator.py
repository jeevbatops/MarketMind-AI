import pandas as pd

from src.analytics.metrics import(
    get_categories_for_revenue_target,
    get_revenue_by_category,
    get_total_orders,
    get_total_revenue,
    get_average_order_value,
    get_average_review_score,
    get_delivery_performance,
    get_delivery_performance_by_state,
    get_delivery_vs_review_analysis,
    get_monthly_orders,
    get_monthly_revenue,
    get_orders_by_status,
    get_payment_method_analysis,
    get_revenue_by_seller,
    get_revenue_by_state,
    get_top_products
)

def generate_business_insights() -> list[dict]:
    insights = []

    # 1. Overall Revenue
    total_revenue = get_total_revenue()

    insights.append({
        "type": "revenue",
        "title" : "Overall Product Revenue",
        "description" : f"Total product revenue is R${total_revenue:,.2f}."
    })

    # 2. Top Performing Category

    categories = get_revenue_by_category()

    if not categories.empty:
        top_category = categories.iloc[0]

        insights.append({
            "type" : "category",
            "title" : "Top Revenue Category",
            "description": (
                f"{top_category['category']} is the highest "
                f"revenue-generating category with "
                f"R${top_category['revenue']:,.2f}."
            )
        })

        if "revenue_share_pct" in categories.columns:
            insights.append({
                "type": "category",
                "title": "Revenue Concentration",
                "description": (
                    f"The top 5 categories contribute "
                    f"{categories.head(5)['revenue_share_pct'].sum():.2f}% "
                    f"of total product revenue."
                )
            })

      # 3. Top-performing customer state
    states = get_revenue_by_state()

    if not states.empty:
        top_state = states.iloc[0]

        insights.append({
            "type": "geography",
            "title": "Top Revenue State",
            "description": (
                f"{top_state['state']} generates the highest "
                f"customer-state revenue at "
                f"R${top_state['revenue']:,.2f}."
            )
        })

    # 4. Highest revenue-generating seller
    sellers = get_revenue_by_seller()

    if not sellers.empty:
        top_seller = sellers.iloc[0]

        insights.append({
            "type": "seller",
            "title": "Top Revenue Seller",
            "description": (
                f"Seller {top_seller['seller_id']} generated "
                f"R${top_seller['revenue']:,.2f} in product sales."
            )
        })

    # 5. Dominant payment method
    payments = get_payment_method_analysis()

    if not payments.empty:
        top_payment = payments.iloc[0]

        insights.append({
            "type": "payment",
            "title": "Dominant Payment Method",
            "description": (
                f"{top_payment['payment_type']} is the leading "
                f"payment method, accounting for "
                f"R${top_payment['total_payment_value']:,.2f} "
                f"in recorded payment value."
            )
        })

    # 6. Overall delivery performance
    delivery = get_delivery_performance()

    if not delivery.empty:
        delivery = delivery.iloc[0]

        insights.append({
            "type": "delivery",
            "title": "Delivery Performance",
            "description": (
                f"Average delivery time is "
                f"{delivery['avg_delivery_days']:.2f} days. "
                f"{delivery['late_delivery_pct']:.2f}% of "
                f"eligible delivered orders arrived late."
            )
        })

    # 7. Worst-performing delivery state
    delivery_states = get_delivery_performance_by_state()

    if not delivery_states.empty:
        worst_state = delivery_states.iloc[0]

        insights.append({
            "type": "delivery",
            "title": "Highest Late Delivery Rate",
            "description": (
                f"{worst_state['state']} has the highest "
                f"late-delivery rate at "
                f"{worst_state['late_delivery_pct']:.2f}%, "
                f"across {worst_state['delivered_orders']} "
                f"delivered orders."
            )
        })

    # 8. Delivery and customer satisfaction
    reviews = get_delivery_vs_review_analysis()

    if not reviews.empty:
        late = reviews[
            reviews["delivery_status"] == "Late"
        ]
        on_time = reviews[
            reviews["delivery_status"] == "On Time"
        ]

        if not late.empty and not on_time.empty:
            late_score = late.iloc[0]["average_review_score"]
            on_time_score = on_time.iloc[0]["average_review_score"]

            score_difference = on_time_score - late_score

            insights.append({
                "type": "customer_satisfaction",
                "title": "Delivery and Customer Satisfaction",
                "description": (
                    f"Late deliveries have an average review score "
                    f"of {late_score:.2f}, compared with "
                    f"{on_time_score:.2f} for on-time deliveries. "
                    f"The difference is {score_difference:.2f} points."
                )
            })

    return insights