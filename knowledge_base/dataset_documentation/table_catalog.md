# MarketMind AI — PostgreSQL Table Catalog

Database: `marketmind_ai`.

## customers
**Grain:** one row per `customer_id`. Primary key: `customer_id`. Includes `customer_unique_id`, ZIP prefix, city, and state. One customer record can be associated with multiple orders.

## orders
**Grain:** one row per `order_id`. Primary key: `order_id`. `customer_id` references `customers`. Includes status and purchase, approval, carrier, customer-delivery, and estimated-delivery timestamps. Use for order counts, status analysis, and lifecycle dates.

## order_items
**Grain:** one item within an order. Composite primary key: `(order_id, order_item_id)`. References `orders`, `products`, and `sellers`. Includes `price`, `freight_value`, and `shipping_limit_date`. Project product revenue uses `price`; freight is separate.

## payments
**Grain:** one payment sequence within an order. Composite primary key: `(order_id, payment_sequential)`. References `orders`. Includes payment type, installments, and `payment_value`. Multiple rows can belong to one order; payment rows are not orders.

## reviews
**Grain:** one review record associated with an order. Composite primary key: `(review_id, order_id)`. Includes score (1–5), comment title/message, creation date, and answer timestamp. A `review_id` can occur with different order IDs.

## products
**Grain:** one row per `product_id`. Includes Portuguese category name, product text-length fields, photo quantity, weight, and dimensions. The source spelling `lenght` is retained in the schema.

## sellers
**Grain:** one row per `seller_id`. Includes seller ZIP prefix, city, and state.

## category_translations
**Grain:** one row per Portuguese category name. Primary key: `product_category_name`; includes English category name. Joins logically to `products` on `product_category_name`; this relationship is not enforced by a foreign key.

## geolocation
**Grain:** multiple geographic observations per ZIP-code prefix. Includes generated `geolocation_id`, ZIP prefix, latitude, longitude, city, and state. Aggregate/select a representative location before joining by ZIP prefix to avoid row multiplication.

## Relationship summary
- customers 1 → many orders
- orders 1 → many order_items
- orders 1 → many payments
- orders 1 → many reviews
- products 1 → many order_items
- sellers 1 → many order_items
- products.category name → category_translations.category name
- customer/seller ZIP prefixes → geolocation ZIP prefixes, after handling multiple geolocation rows
