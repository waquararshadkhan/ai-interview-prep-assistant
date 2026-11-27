# Linked Lists, Stacks and Queues

## Linked list vs array
A linked list stores nodes that point to the next node. Inserting or deleting at a known node is O(1), but reaching the i-th element is O(n) because there is no random access. Arrays give O(1) indexing but O(n) middle insertion. Choose a linked list when you insert and delete often at known positions; choose an array when you index often.

## Reversing a linked list
Walk the list keeping three pointers: prev, curr and next. Point curr.next to prev, then move all three forward. O(n) time, O(1) space.
```python
def reverse(head):
    prev = None
    while head:
        nxt = head.next
        head.next = prev
        prev, head = head, nxt
    return prev
```

## Stack
A stack is last-in, first-out (LIFO): push and pop at the top in O(1). Uses: matching brackets (push opening brackets, pop on closing ones), undo history, evaluating expressions, and the "monotonic stack" pattern for next-greater-element problems.

## Queue
A queue is first-in, first-out (FIFO). In Python use collections.deque, which gives O(1) append and popleft; list.pop(0) is O(n). Queues power breadth-first search and task scheduling.
