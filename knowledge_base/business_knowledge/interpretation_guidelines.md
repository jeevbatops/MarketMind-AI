# MarketMind AI — Business Interpretation Guidelines

These are project rules for interpreting the historical Olist data.

## Separate measurement from explanation
A metric describes observed data; it does not automatically explain why it happened. Say “late orders had a lower average review score” rather than “late delivery caused lower reviews.” Use “associated with,” “may indicate,” or “warrants investigation” where appropriate.

## State denominators
When reporting a percentage, explain its population. The late-delivery rate uses delivered orders with required actual and estimated timestamps. Review averages use available review records. Category share uses the category-revenue total included in that analysis.

## Do not conflate measures
- Product revenue: `SUM(order_items.price)`.
- Freight: `order_items.freight_value`.
- Payment value: `SUM(payments.payment_value)`.
- Order count: count of `orders`.
- Payment-record count: count of `payments`.

These measures have different grains and meanings. Do not call payment records orders or describe product revenue as cash collected.

## Respect table grain
Identify each table's grain before joining. Joining order items and payments at row level can multiply records because both are one-to-many from orders. Aggregate each child table before combining measures. Geolocation has multiple rows per ZIP prefix and also requires care.

## Handle missing data carefully
Missing timestamps can be expected for orders that have not reached a lifecycle stage. Evaluate missingness by status and metric eligibility. Never invent missing dates. State exclusions and eligible populations when relevant.

## Respect historical coverage
The dataset covers 2016–2018 and ends in September 2018. Do not describe results as current or live. Treat September 2018 as potentially incomplete.

## Label geography precisely
Customer state and seller state are different dimensions. Label them explicitly. Include sample sizes when comparing state-level rates; small samples can produce volatile percentages.

## Preserve untranslated categories
Some product category names have no English translation. Preserve their contribution using an explicit unknown/untranslated label rather than silently dropping them.

## Keep recommendations proportional to evidence
A high late-delivery rate may justify a logistics investigation; it does not prove the cause. Revenue concentration may justify monitoring category exposure; it does not prove risk will materialize. Lower review scores among late orders may justify further analysis; it does not establish causality.

## Assistant response checklist
1. Retrieve actual metrics or source data; never invent figures.
2. State metric scope when it affects interpretation.
3. Include units, currency, time period, and denominator where relevant.
4. Separate observed facts from hypotheses.
5. Mention material data limitations.
6. If sources do not support an answer, say what is missing rather than guessing.
