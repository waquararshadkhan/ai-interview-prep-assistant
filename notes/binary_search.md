# Binary Search

## How binary search works
Binary search finds a target in a sorted array by repeatedly halving the search range. Compare the target with the middle element: if equal, done; if smaller, search the left half; if larger, search the right half. It takes O(log n) time and O(1) space (iterative version).
```python
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
```

## Common binary search mistakes
Off-by-one errors are the usual bug: decide whether hi is inclusive (lo <= hi) or exclusive (lo < hi) and update lo/hi consistently. Forgetting mid + 1 or mid - 1 causes infinite loops. The array must be sorted; on unsorted data binary search gives wrong answers.

## Binary search on the answer
Binary search also works on a range of possible answers when a condition is monotonic (false, false, ..., true, true). Examples: minimum capacity to ship packages within D days, or the smallest speed to eat all bananas in H hours. Search the answer range and use a check function to decide which half to keep.
