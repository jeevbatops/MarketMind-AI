# Analytical Methodology

## Product revenue
Sum of `order_items.price`; freight excluded. Current project metric includes
all order statuses unless a function specifies otherwise.

## Average order value
Project definition: product revenue divided by total orders. State the
denominator and population when reporting it.

## Delivery performance
Eligible delivered orders require the actual and estimated timestamps used
by the calculation. Late means actual delivery occurred after the estimate.
Orders missing required timestamps are excluded.

## Reviews
Average review score is the mean of available review records on a 1–5 scale,
not necessarily a unique-customer satisfaction measure.

## Join grain
Orders, items, payments, and reviews can have one-to-many relationships.
Aggregate child tables to the intended grain before joining to avoid fan-out.

## Historical scope
The Olist dataset covers 2016 through September 2018. The final month may
be incomplete and should not be interpreted as a full-month trend.
