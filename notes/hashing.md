# Hash Maps and Sets

## How a hash map works
A hash map (Python dict) stores key-value pairs. A hash function turns the key into an index of an internal array. Lookup, insert and delete are O(1) on average. When two keys land in the same slot (a collision), the map resolves it with chaining or open addressing; in the worst case many collisions make operations O(n).

## Two Sum with a hash map
For an unsorted array, store each number's index in a dict as you scan. For each number x, check whether target - x is already in the dict. This is O(n) time and O(n) space, versus O(n^2) for checking every pair.
```python
def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
```

## Counting and grouping
Hash maps are the standard tool for frequency counts (collections.Counter), detecting duplicates, and grouping items by a key, such as grouping anagrams by their sorted letters. A hash set answers "have I seen this before?" in O(1) average time.
