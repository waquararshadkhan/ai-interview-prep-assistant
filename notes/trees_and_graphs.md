# Trees and Graphs

## Binary search tree
In a binary search tree (BST), every node's left subtree has smaller values and its right subtree has larger values. Search, insert and delete take O(h), where h is the height: O(log n) when balanced, O(n) when the tree degenerates into a line. An in-order traversal of a BST visits values in sorted order.

## Tree traversals
Depth-first traversals: pre-order (node, left, right), in-order (left, node, right) and post-order (left, right, node). Level-order traversal visits the tree level by level using a queue, which is breadth-first search on a tree.

## BFS vs DFS
Breadth-first search (BFS) explores neighbours level by level with a queue; it finds the shortest path in an unweighted graph. Depth-first search (DFS) goes as deep as possible first using recursion or a stack; it suits cycle detection, topological sort and exploring connected components. Both run in O(V + E) on an adjacency list. Keep a visited set so you do not process a node twice.

## Dijkstra's algorithm
Dijkstra finds shortest paths from one source in a graph with non-negative edge weights. It repeatedly takes the unvisited node with the smallest known distance from a min-heap and relaxes its edges. With a binary heap it runs in O((V + E) log V). It does not work with negative weights; use Bellman-Ford for those.
