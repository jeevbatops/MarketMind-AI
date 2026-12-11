# MarketMind AI — Metric Definitions

**Dataset:** Olist Brazilian E-Commerce (2016–2018)  
**Currency:** Brazilian Real (BRL / R$)

These are the current project's metric definitions, not official accounting definitions.

## Product revenue
Sum of `order_items.price`. Freight (`freight_value`) is excluded. The current implementation includes item rows across all order statuses; it is not restricted to delivered orders. Current result: **R$13,591,643.70**. Call this *product revenue*, not cash collected or recognized accounting revenue.

## Order count
Count of rows in `orders`, one row per `order_id`. Current result: **99,441**.

## Average order value (AOV)
Product revenue divided by total order count. The current denominator includes all orders, including any without item rows. Calculate from unrounded values and round only for display.

## Revenue by category
Sum item prices grouped by product category, joining `order_items` to `products` and then `category_translations`. Preserve untranslated/missing categories as `Unknown`; do not silently drop them. Leading category: `health_beauty`, **R$1,258,681.34**. Current profiling found 1,627 category rows without an English translation; translation coverage was approximately 98.56%.

## Category revenue share
Category revenue divided by total category revenue, multiplied by 100. Cumulative share is the running total after sorting categories from highest to lowest revenue. This measures concentration; it does not explain its cause.

## Monthly revenue
Sum `order_items.price` grouped by the month of `orders.order_purchase_timestamp`. This is purchase-month product revenue, not payment or delivery-month revenue. The dataset ends in September 2018, which may be an incomplete final month; do not interpret its low observed value as a real collapse.

## Monthly orders
Count orders by `order_purchase_timestamp` month. Monthly order counts can include orders without item rows, whereas monthly revenue requires item rows, so their month counts may differ.

## Revenue by customer state
Sum item prices grouped by the customer's state through `orders` and `customers`. This is customer geography, not seller geography. Leading state: SP, **R$5,202,955.05**.

## Revenue by seller
Sum item prices grouped by seller through `order_items` and `sellers`. Leading seller in the current analysis: `4869f7a5dfa277a7dca6462dcf3b52b2`, seller state SP, **R$229,472.63**.

## Payment value by method
Sum `payments.payment_value` grouped by `payment_type`. Payment grain is `(order_id, payment_sequential)`; an order may have multiple payment rows. Credit card: 76,795 records and **R$12,542,084.19**. Total payment value is **R$13,591,643.19**, differing from product revenue by R$0.51. Do not treat these measures as interchangeable.

## Delivery performance
Eligible population: delivered orders with required actual and estimated timestamps. Actual delivery days = customer delivery timestamp minus purchase timestamp. Estimated delivery days = estimated delivery timestamp minus purchase timestamp. Late means actual delivery timestamp is later than estimated timestamp.

Current result: 96,470 eligible delivered orders; average actual delivery 12.56 days; average estimated delivery 23.74 days; 7,826 late orders; late rate 8.11%; average delay among late orders 9.55 days. There are 96,478 delivered orders overall; 8 lack timestamps required by this calculation.

## Delivery by state
Group delivery lateness by customer state. Include sample size when comparing rates. AL has the highest observed rate in the current analysis: 23.93% across 397 eligible delivered orders.

## Delivery versus review score
Late orders average 2.57; on-time orders average 4.29; observed difference 1.72 points. This is an association, not proof that lateness caused lower scores.

## Average review score
Arithmetic mean of `reviews.review_score`, on a 1–5 scale. It is an average of available review records, not necessarily a unique-customer satisfaction score.
