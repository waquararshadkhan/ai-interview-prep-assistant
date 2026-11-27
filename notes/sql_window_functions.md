# SQL Window Functions and CTEs

## What window functions do
A window function computes a value across a set of related rows without collapsing them, unlike GROUP BY. Syntax: function() OVER (PARTITION BY ... ORDER BY ...). PARTITION BY splits rows into groups; ORDER BY sets the order inside each group.

## ROW_NUMBER vs RANK vs DENSE_RANK
ROW_NUMBER gives unique numbers 1, 2, 3 even for ties. RANK gives ties the same number and then skips (1, 1, 3). DENSE_RANK gives ties the same number without gaps (1, 1, 2). Use DENSE_RANK for "Nth highest salary" questions so ties are handled correctly.

## Top N per group
To get the top 2 products by revenue in each category, number rows inside each category and filter:
```sql
WITH ranked AS (
  SELECT category, product, revenue,
         ROW_NUMBER() OVER (PARTITION BY category ORDER BY revenue DESC) AS rn
  FROM sales
)
SELECT category, product, revenue FROM ranked WHERE rn <= 2;
```
You need the CTE or a subquery because window functions cannot be used directly in WHERE.

## Running totals and LAG
SUM(amount) OVER (ORDER BY order_date) gives a running total. LAG(col) returns the previous row's value and LEAD(col) the next one, which makes month-over-month change easy: revenue - LAG(revenue) OVER (ORDER BY month).

## CTEs
A common table expression (WITH name AS (...)) names a subquery so a long query reads top to bottom. CTEs can be chained, and a recursive CTE can walk hierarchies such as an org chart.
