# SQL Basics

## Order of execution
SQL runs clauses in this logical order: FROM (and JOIN) -> WHERE -> GROUP BY -> HAVING -> SELECT -> DISTINCT -> ORDER BY -> LIMIT. This is why you cannot use a SELECT alias inside WHERE (WHERE runs before SELECT), but you can use it in ORDER BY in most databases.

## WHERE vs HAVING
WHERE filters individual rows before grouping. HAVING filters groups after GROUP BY, so it can use aggregates like COUNT or SUM.
```sql
SELECT city, COUNT(*) AS orders
FROM orders
WHERE status = 'delivered'      -- row filter
GROUP BY city
HAVING COUNT(*) > 100;          -- group filter
```

## GROUP BY and aggregates
GROUP BY collapses rows with the same values into one row per group, and aggregate functions (COUNT, SUM, AVG, MIN, MAX) summarise each group. Every selected column must either be in the GROUP BY or be inside an aggregate. COUNT(*) counts rows; COUNT(column) skips NULLs.

## NULL handling
NULL means unknown, so any comparison with NULL (even NULL = NULL) is not true. Use IS NULL / IS NOT NULL to test it, and COALESCE(col, default) to replace it. Aggregates like SUM and AVG ignore NULLs, which can quietly change an average.
