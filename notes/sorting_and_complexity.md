# Sorting and Complexity

## Big-O basics
Big-O describes how running time or memory grows with input size n, ignoring constants. Common classes from fastest to slowest: O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n). Nested loops over the same input are usually O(n^2); halving the input each step gives O(log n).

## Merge sort vs quick sort
Merge sort splits the array in half, sorts each half recursively and merges them: always O(n log n), stable, but needs O(n) extra space. Quick sort picks a pivot and partitions around it: O(n log n) on average and in place, but O(n^2) in the worst case (for example a bad pivot on already-sorted data). Python's built-in sort is Timsort, a stable O(n log n) hybrid of merge sort and insertion sort.

## Heaps and top-k problems
A heap keeps the smallest (min-heap) or largest element at the top; push and pop are O(log n). For "k largest elements", keep a min-heap of size k: push each element and pop when the size exceeds k. This is O(n log k), better than sorting everything when k is small. Python's heapq module is a min-heap.
