
from src.database import engine
from sqlalchemy import text
import pandas as pd

def get_total_revenue() -> float:
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT COALESCE(SUM(price), 0)
                FROM order_items;
            """)
        )

        total_revenue = result.scalar_one()

        return float(total_revenue)


def get_total_orders() -> int:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT COUNT(*) FROM orders")
        )

        total_orders = result.scalar_one()

        return int(total_orders)

def get_average_order_value() -> float:
    avg_order_value = get_total_revenue()/get_total_orders()

    return float(avg_order_value)

def get_average_review_score() -> float:
    #Open connection
    with engine.connect() as connection:
        result = connection.execute(text("""
        select avg(review_score) from reviews

        """))

    avg_reviews = result.scalar_one()

    return float(avg_reviews)

def get_revenue_by_category() -> pd.DataFrame:
    query = text("""
        SELECT
            COALESCE(
                ct.product_category_name_english,
                'Unknown'
            ) AS category,
            SUM(oi.price) AS revenue
        FROM order_items oi
        LEFT JOIN products p
            ON oi.product_id = p.product_id
        LEFT JOIN category_translations ct
            ON p.product_category_name = ct.product_category_name
        GROUP BY category
        ORDER BY revenue DESC;
    """)

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    total_revenue = df["revenue"].sum()
    if total_revenue > 0:
        df["revenue_share_pct"] = ((df["revenue"] / total_revenue) * 100).round(2)
        df["cumulative_revenue_pct"] = ((df["revenue"].cumsum() / total_revenue) * 100).round(2)
    else:
        df["revenue_share_pct"] = 0.0
        df["cumulative_revenue_pct"] = 0.0

    return df

def get_categories_for_revenue_target(
    target_pct: float = 80.0
) -> int:
    df = get_revenue_by_category()

    categories_needed = (
        df["cumulative_revenue_pct"] >= target_pct
    ).idxmax()

    return int(categories_needed + 1)

def get_monthly_revenue() -> pd.DataFrame:
    query = text("""
        SELECT
            DATE_TRUNC('month', o.order_purchase_timestamp) AS month,
            SUM(oi.price) AS revenue
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY month
        ORDER BY month;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_monthly_orders() -> pd.DataFrame:
    query = text("""
        SELECT
            DATE_TRUNC('month', order_purchase_timestamp) AS month,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY month
        ORDER BY month;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_orders_by_status() -> pd.DataFrame:
    query = text("""
        SELECT
            order_status,
            COUNT(*) AS total_orders
        FROM orders
        GROUP BY order_status
        ORDER BY total_orders DESC;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_revenue_by_state() -> pd.DataFrame:
    query = text("""
        SELECT
            c.customer_state AS state,
            SUM(oi.price) AS revenue
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY c.customer_state
        ORDER BY revenue DESC;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_revenue_by_seller() -> pd.DataFrame:
    query = text("""
        SELECT
            s.seller_id,
            s.seller_state,
            SUM(oi.price) AS revenue
        FROM order_items oi
        JOIN sellers s ON oi.seller_id = s.seller_id
        GROUP BY s.seller_id, s.seller_state
        ORDER BY revenue DESC;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_payment_method_analysis() -> pd.DataFrame:
    query = text("""
        SELECT
            payment_type,
            COUNT(*) AS payment_records,
            SUM(payment_value) AS total_payment_value,
            AVG(payment_value) AS average_payment_value
        FROM payments
        GROUP BY payment_type
        ORDER BY total_payment_value DESC;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)


def get_top_products(limit: int = 10) -> pd.DataFrame:
    query = text("""
        SELECT
            p.product_id,
            COALESCE(ct.product_category_name_english, 'Unknown') AS category,
            SUM(oi.price) AS revenue,
            COUNT(*) AS units_sold
        FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
        LEFT JOIN category_translations ct
            ON p.product_category_name = ct.product_category_name
        GROUP BY p.product_id, category
        ORDER BY revenue DESC
        LIMIT :limit;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection, params={"limit": limit})



def get_delivery_performance() -> pd.DataFrame:
    query = text("""
        SELECT
            COUNT(*) AS delivered_orders,

            ROUND(AVG(
                EXTRACT(EPOCH FROM (
                    order_delivered_customer_date -
                    order_purchase_timestamp
                )) / 86400.0
            )::numeric, 2) AS avg_delivery_days,

            ROUND(AVG(
                EXTRACT(EPOCH FROM (
                    order_estimated_delivery_date -
                    order_purchase_timestamp
                )) / 86400.0
            )::numeric, 2) AS avg_estimated_delivery_days,

            COUNT(*) FILTER (
                WHERE order_delivered_customer_date >
                      order_estimated_delivery_date
            ) AS late_orders,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE order_delivered_customer_date >
                          order_estimated_delivery_date
                ) / NULLIF(COUNT(*), 0),
                2
            ) AS late_delivery_pct,

            ROUND(AVG(
                EXTRACT(EPOCH FROM (
                    order_delivered_customer_date -
                    order_estimated_delivery_date
                )) / 86400.0
            ) FILTER (
                WHERE order_delivered_customer_date >
                      order_estimated_delivery_date
            )::numeric, 2) AS avg_delay_days

        FROM orders
        WHERE order_status = 'delivered'
          AND order_delivered_customer_date IS NOT NULL
          AND order_estimated_delivery_date IS NOT NULL;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)



def get_delivery_performance_by_state() -> pd.DataFrame:
    query = text("""
        SELECT
            c.customer_state AS state,
            COUNT(*) AS delivered_orders,

            ROUND(AVG(
                EXTRACT(EPOCH FROM (
                    o.order_delivered_customer_date -
                    o.order_purchase_timestamp
                )) / 86400.0
            )::numeric, 2) AS avg_delivery_days,

            COUNT(*) FILTER (
                WHERE o.order_delivered_customer_date >
                      o.order_estimated_delivery_date
            ) AS late_orders,

            ROUND(
                100.0 * COUNT(*) FILTER (
                    WHERE o.order_delivered_customer_date >
                          o.order_estimated_delivery_date
                ) / NULLIF(COUNT(*), 0),
                2
            ) AS late_delivery_pct

        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id

        WHERE o.order_status = 'delivered'
          AND o.order_delivered_customer_date IS NOT NULL
          AND o.order_estimated_delivery_date IS NOT NULL

        GROUP BY c.customer_state
        ORDER BY late_delivery_pct DESC;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)



def get_delivery_vs_review_analysis() -> pd.DataFrame:
    query = text("""
        SELECT
            CASE
                WHEN o.order_delivered_customer_date >
                     o.order_estimated_delivery_date
                THEN 'Late'
                ELSE 'On Time'
            END AS delivery_status,

            COUNT(*) AS total_reviews,
            ROUND(AVG(r.review_score)::numeric, 2)
                AS average_review_score

        FROM orders o
        JOIN reviews r ON o.order_id = r.order_id

        WHERE o.order_status = 'delivered'
          AND o.order_delivered_customer_date IS NOT NULL
          AND o.order_estimated_delivery_date IS NOT NULL
          AND r.review_score IS NOT NULL

        GROUP BY delivery_status
        ORDER BY delivery_status;
    """)

    with engine.connect() as connection:
        return pd.read_sql(query, connection)
