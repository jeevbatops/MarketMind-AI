# Olist Dataset — MarketMind Data Guide

## Scope
MarketMind AI uses the public Olist Brazilian E-Commerce dataset covering 2016–2018. It is historical data, not a live operational feed. It is stored in PostgreSQL database `marketmind_ai`.

## Source CSV files
1. `olist_customers_dataset.csv`
2. `olist_geolocation_dataset.csv`
3. `olist_order_items_dataset.csv`
4. `olist_order_payments_dataset.csv`
5. `olist_order_reviews_dataset.csv`
6. `olist_orders_dataset.csv`
7. `olist_products_dataset.csv`
8. `olist_sellers_dataset.csv`
9. `product_category_name_translation.csv`

## Imported row counts
| Table | Rows |
|---|---:|
| customers | 99,441 |
| geolocation | 1,000,163 |
| order_items | 112,650 |
| payments | 103,886 |
| reviews | 99,224 |
| orders | 99,441 |
| products | 32,951 |
| sellers | 3,095 |
| category_translations | 71 |

## Order status profile
| Status | Orders |
|---|---:|
| delivered | 96,478 |
| shipped | 1,107 |
| canceled | 625 |
| unavailable | 609 |
| invoiced | 314 |
| processing | 301 |
| created | 5 |
| approved | 2 |

Missing timestamps must be interpreted alongside order status. A missing delivery date for an order that has not reached delivery may be expected. Eight delivered orders lack one or more timestamps required by the current delivery calculation.

## Data characteristics
- `orders` has 99,441 unique orders.
- `order_items` has 112,650 item rows; one order can have multiple items.
- `payments` has 103,886 payment rows; one order can have multiple payment records.
- `reviews` has 99,224 rows. The source contains 814 repeated `review_id` values, with repeated IDs associated with different orders. The imported primary key is `(review_id, order_id)`.
- Payment primary key is `(order_id, payment_sequential)`.
- Six checked foreign-key orphan checks returned zero after ingestion.

## Geography
`customers` stores customer city/state/ZIP prefix. `sellers` stores seller city/state/ZIP prefix. `geolocation` stores ZIP-prefix coordinates and contains over one million rows. It is not a one-row-per-ZIP lookup without aggregation or deduplication. Always distinguish customer geography from seller geography.

## Category translations
`category_translations` maps Portuguese category names to English names and joins to `products` by `product_category_name`. Some categories lack translations; retain their revenue using an explicit unknown/untranslated label.

## Time boundary
The dataset ends in September 2018. Treat September 2018 as a potentially incomplete final month.

## Join safety
`orders` has one-to-many relationships with `order_items`, `payments`, and `reviews`. Joining order items and payments directly at row level can multiply records and inflate sums. Aggregate each child table to the intended common grain before combining measures. Geolocation can also multiply rows when joined by ZIP prefix without first handling multiple observations.

## Limitations
Do not use this historical dataset to claim current Olist performance, live inventory, real-time delivery status, or current customer behavior.
