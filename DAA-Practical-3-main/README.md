##  Max Heap Algorithm

## Aim

To implement the Max Heap algorithm in Python and understand the process of building a Max Heap using the heap data structure.

## Introduction

A **Max Heap** is a complete binary tree in which the value of every parent node is greater than or equal to the values of its child nodes. The largest element is always stored at the root of the heap. Max Heaps are widely used in Heap Sort, Priority Queues, and scheduling algorithms.

## Algorithm

1. Read the input elements from the user.
2. Store the elements in an array.
3. Start from the last non-leaf node.
4. Compare the parent node with its left and right child.
5. If either child is greater than the parent, swap them.
6. Continue the heapify process until the Max Heap property is satisfied.
7. Display the resulting Max Heap.

## Time Complexity

* **Building Max Heap:** **O(n)**
* **Heapify Operation:** **O(log n)**

## Space Complexity

* **O(1)** (excluding recursion stack)
* **O(log n)** recursion stack (if recursive heapify is used)

## Advantages

* Efficient insertion and deletion operations.
* The maximum element can be accessed in constant time.
* Used in implementing Priority Queues.
* Forms the basis of the Heap Sort algorithm.

## Disadvantages

* Searching for an arbitrary element is not efficient.
* More complex to implement than simple arrays or linked lists.
* Not suitable when frequent searching is required.

## Applications

* Heap Sort algorithm.
* Priority Queue implementation.
* CPU scheduling.
* Graph algorithms such as Prim's and Dijkstra's.
* Event-driven simulations.

## Conclusion

The Max Heap is an efficient tree-based data structure that maintains the largest element at the root. It allows quick access to the maximum element and supports efficient insertion and deletion operations. Due to its **O(n)** heap construction time and **O(log n)** heap operations, the Max Heap is widely used in sorting algorithms, priority queues, and scheduling applications.
