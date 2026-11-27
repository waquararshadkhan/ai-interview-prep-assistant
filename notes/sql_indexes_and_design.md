# SQL Indexes and Database Design

## What an index does
An index is a separate sorted structure (usually a B-tree) that lets the database find rows without scanning the whole table, turning lookups from O(n) into roughly O(log n). Indexes speed up WHERE, JOIN and ORDER BY on the indexed columns but slow down INSERT, UPDATE and DELETE, because the index must be updated too, and they use extra storage.

## Primary key vs foreign key
A primary key uniquely identifies each row and cannot be NULL. A foreign key is a column that references another table's primary key, enforcing that the referenced row exists (referential integrity).

## Normalisation
Normalisation organises tables to remove duplicated data. 1NF: each column holds single atomic values. 2NF: every non-key column depends on the whole primary key. 3NF: non-key columns depend only on the key, not on other non-key columns. Analytics warehouses often denormalise on purpose (star schema) to make reads faster.

## DELETE vs TRUNCATE vs DROP
DELETE removes chosen rows (with WHERE) and can be rolled back inside a transaction. TRUNCATE removes all rows quickly without row-by-row logging. DROP removes the whole table, including its structure.
