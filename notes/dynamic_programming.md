# Dynamic Programming

## What dynamic programming is
Dynamic programming (DP) solves problems with overlapping subproblems and optimal substructure by solving each subproblem once and storing its result. Signs a problem needs DP: "count the number of ways", "minimum/maximum cost", or "is it possible", where choices depend on earlier choices.

## Memoization vs tabulation
Memoization is top-down: write the natural recursion and cache results (functools.lru_cache in Python). Tabulation is bottom-up: fill a table from the smallest subproblems upward with loops. Tabulation avoids recursion-depth limits and often allows space optimisation; memoization is quicker to write.

## Fibonacci and climbing stairs
The number of ways to climb n stairs taking 1 or 2 steps is ways(n) = ways(n-1) + ways(n-2), the Fibonacci recurrence. Plain recursion is O(2^n); DP makes it O(n), and keeping only the last two values makes space O(1).
```python
def climb(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a + b
    return a
```

## 0/1 knapsack
Given items with weights and values and a capacity W, choose items (each at most once) to maximise value. dp[w] = best value with capacity w; for each item, loop w from W down to the item's weight: dp[w] = max(dp[w], dp[w - weight] + value). Time O(n * W), space O(W).
