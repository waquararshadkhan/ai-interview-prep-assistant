# SQL Joins

## Types of joins
INNER JOIN returns only rows that match in both tables. LEFT JOIN returns every row from the left table plus matches from the right, with NULLs where there is no match. RIGHT JOIN is the mirror image. FULL OUTER JOIN returns all rows from both sides. CROSS JOIN returns every combination of rows (a Cartesian product).

## Finding rows with no match
To find customers who never ordered, LEFT JOIN orders and keep rows where the right side is NULL:
```sql
SELECT c.customer_id
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;
```
NOT EXISTS with a correlated subquery gives the same result and is often equally fast.

## Self join
A self join joins a table to itself with two aliases. Classic example: an employees table with a manager_id column; join e to m ON e.manager_id = m.employee_id to show each employee next to their manager's name.

## Duplicate rows after a join
If the join key is not unique on one side, each matching row is repeated, which inflates SUM and COUNT. Check key uniqueness first, or aggregate one table in a subquery before joining.
