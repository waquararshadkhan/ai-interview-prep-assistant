# Sliding Window

## When to use a sliding window
Use a sliding window when the problem asks about a contiguous subarray or substring, for example "longest substring without repeating characters", "maximum sum of k consecutive elements" or "smallest subarray with sum at least S". Instead of recomputing every subarray (O(n^2) or worse), you keep a window [left, right] and update its state as it moves, giving O(n).

## Fixed-size window
For a window of exactly k elements, add the element entering on the right and remove the one leaving on the left.
```python
def max_sum_k(nums, k):
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best
```

## Variable-size window
Grow the window by moving right; when the window breaks a condition, shrink it by moving left until it is valid again. Example: longest substring without repeating characters keeps a set (or a last-seen index map) of characters in the window and moves left past the previous occurrence of a repeated character. Each index enters and leaves the window at most once, so the total work is O(n).
