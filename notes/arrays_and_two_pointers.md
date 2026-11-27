# Arrays and Two Pointers

## Arrays: access and insertion cost
An array stores elements in contiguous memory, so reading or writing by index is O(1). Inserting or deleting in the middle is O(n) because later elements must shift. Appending to a dynamic array (Python list) is O(1) amortised: the array occasionally doubles its capacity and copies everything, but averaged over many appends each append is constant time.

## Two pointers technique
Two pointers uses two indices that move through the data, usually from both ends or at different speeds. It turns many O(n^2) brute-force pair searches into O(n). Classic uses: pair with a target sum in a sorted array, reversing an array in place, removing duplicates from a sorted array, and checking if a string is a palindrome.

Example - pair sum in a sorted array:
```python
def pair_sum(nums, target):
    i, j = 0, len(nums) - 1
    while i < j:
        s = nums[i] + nums[j]
        if s == target:
            return i, j
        if s < target:
            i += 1
        else:
            j -= 1
    return None
```
It works because the array is sorted: if the sum is too small, only moving the left pointer right can increase it.

## Fast and slow pointers
A slow pointer moves one step and a fast pointer moves two steps. If a linked list has a cycle, the fast pointer eventually meets the slow one (Floyd's cycle detection), using O(1) extra space. The same idea finds the middle of a linked list: when fast reaches the end, slow is at the middle.

## Prefix sums
A prefix sum array stores prefix[i] = sum of the first i elements. The sum of any range [l, r] is prefix[r+1] - prefix[l], so range-sum queries become O(1) after O(n) preprocessing. Combined with a hash map, prefix sums count subarrays with a given sum in O(n).
