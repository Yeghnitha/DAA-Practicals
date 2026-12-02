# Sorting Algorithms in Python

## Overview

This project demonstrates the implementation of five fundamental sorting algorithms in Python:

* Bubble Sort
* Selection Sort
* Insertion Sort
* Merge Sort
* Quick Sort

Each program:

* Accepts user input.
* Sorts the given list in ascending order.
* Measures the execution time using Python's `time.perf_counter()` function.
* Displays the algorithm's time and space complexities.

The project is intended for beginners and students who want to understand the working, efficiency, and performance of different sorting algorithms.

---

## Algorithms Implemented

### 1. Bubble Sort

Bubble Sort repeatedly compares adjacent elements and swaps them if they are in the wrong order until the list is sorted.

* Best Case: **O(n)**
* Average Case: **O(n²)**
* Worst Case: **O(n²)**
* Space Complexity: **O(1)**

---

### 2. Selection Sort

Selection Sort repeatedly selects the smallest element from the unsorted portion and places it at the correct position.

* Best Case: **O(n²)**
* Average Case: **O(n²)**
* Worst Case: **O(n²)**
* Space Complexity: **O(1)**

---

### 3. Insertion Sort

Insertion Sort builds the sorted array one element at a time by inserting each element into its proper position.

* Best Case: **O(n)**
* Average Case: **O(n²)**
* Worst Case: **O(n²)**
* Space Complexity: **O(1)**

---

### 4. Merge Sort

Merge Sort uses the divide-and-conquer technique by recursively dividing the array into smaller halves and then merging them in sorted order.

* Best Case: **O(n log n)**
* Average Case: **O(n log n)**
* Worst Case: **O(n log n)**
* Space Complexity: **O(n)**

---

### 5. Quick Sort

Quick Sort also follows the divide-and-conquer approach by selecting a pivot element and partitioning the array around it.

* Best Case: **O(n log n)**
* Average Case: **O(n log n)**
* Worst Case: **O(n²)**
* Space Complexity:

  * Best/Average: **O(log n)**
  * Worst: **O(n)**

---

## Features

* User-friendly console input.
* Execution time measurement using `time.perf_counter()`.
* Displays sorted output clearly.
* Includes time and space complexity analysis.
* Easy-to-understand Python implementations.

---

## Requirements

* Python 3.x

No external libraries are required. The programs only use Python's built-in `time` module.

---

## How to Run

1. Save the Python program.
2. Open a terminal or command prompt.
3. Run the program using:

```bash
python filename.py
```

4. Enter the number of elements.
5. Enter the array elements.
6. View the sorted array, execution time, and complexity analysis.

---

# Summary

This project implements and compares five widely used sorting algorithms in Python. Each algorithm accepts user input, sorts the data, measures execution time, and reports its computational complexity. Through this comparison, users can observe how different algorithms behave with the same dataset and understand their strengths and limitations. The project serves as a practical introduction to algorithm analysis and performance evaluation.

---

# Design and Analysis of Algorithms (DAA) – Practical Implementations Using Python

## 1. Introduction

Design and Analysis of Algorithms (DAA) is an important subject in Computer Science that focuses on designing efficient algorithms to solve computational problems. It helps us understand how different algorithms work and how their performance can be evaluated based on time and space complexity.

This repository contains the Python implementations of various DAA practical programs. These programs demonstrate important algorithmic techniques such as Dynamic Programming, Greedy Algorithms, Graph Traversal, Recursion, and Optimization.

Each program accepts input from the user, processes it using the respective algorithm, and displays the output.

## 2. Objectives

- To understand the working principles of different algorithms.
- To implement algorithmic techniques using Python programming.
- To solve optimization problems using Dynamic Programming.
- To understand graph traversal techniques such as BFS and DFS.
- To implement Minimum Spanning Tree algorithms.
- To find shortest paths in weighted graphs.
- To analyze the time and space complexity of algorithms.
- To improve logical thinking and problem-solving skills.

## 3. Algorithms Implemented

### Practical 5 – 0/1 Knapsack Problem

The 0/1 Knapsack Problem is an optimization problem that uses Dynamic Programming. The objective is to select items with maximum total value without exceeding the given knapsack capacity.

Each item can either be selected completely or not selected.

**Approach:** Dynamic Programming

**Time Complexity:** O(n × W)

**Space Complexity:** O(n × W)

### Practical 6 – Matrix Chain Multiplication

Matrix Chain Multiplication is a Dynamic Programming problem used to determine the most efficient order of multiplying a sequence of matrices.

It minimizes the total number of scalar multiplications by finding the optimal parenthesization.

**Approach:** Dynamic Programming

**Time Complexity:** O(n³)

**Space Complexity:** O(n²)

### Practical 7 – Making Change Problem

The Making Change Problem determines the minimum number of coins required to make a given amount using the available coin denominations.

Dynamic Programming is used to calculate the minimum number of coins needed for each amount.

**Approach:** Dynamic Programming

**Time Complexity:** O(n × m), where n is the amount and m is the number of coin denominations.

**Space Complexity:** O(n)

### Practical 8 – Breadth-First Search (BFS)

Breadth-First Search is a graph traversal algorithm that visits vertices level by level. It starts from a selected vertex and explores all its adjacent vertices before moving to the next level.

It uses a queue to maintain the traversal order.

**Approach:** Graph Traversal

**Data Structure:** Queue

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

### Practical 8 – Depth-First Search (DFS)

Depth-First Search is a graph traversal algorithm that explores one branch as deeply as possible before backtracking.

It uses recursion and a visited set to avoid visiting the same vertex repeatedly.

**Approach:** Graph Traversal

**Data Structure:** Recursion / Call Stack

**Time Complexity:** O(V + E)

**Space Complexity:** O(V)

### Practical 9 – Prim's Algorithm

Prim's Algorithm is a Greedy Algorithm used to find the Minimum Spanning Tree of a connected, weighted, undirected graph.

It starts from a selected vertex and repeatedly adds the minimum-weight edge connecting the selected vertices to an unselected vertex.

**Approach:** Greedy Algorithm

**Time Complexity:** O(V²) for the adjacency matrix implementation.

### Practical 10 – Kruskal's Algorithm

Kruskal's Algorithm is a Greedy Algorithm used to construct a Minimum Spanning Tree.

It sorts all edges in increasing order of weight and selects edges that do not form a cycle until the spanning tree is constructed.

**Approach:** Greedy Algorithm

**Time Complexity:** O(E log E) for edge sorting, with the given basic Union-Find implementation.

### Practical 11 – Floyd-Warshall Algorithm

The Floyd-Warshall Algorithm is used to find the shortest distances between all pairs of vertices in a weighted graph.

It uses Dynamic Programming to update the shortest distance by considering each vertex as an intermediate vertex.

**Approach:** Dynamic Programming

**Time Complexity:** O(V³)

**Space Complexity:** O(V²)

### Practical 12 – Travelling Salesman Problem (TSP)

The Travelling Salesman Problem finds the minimum-cost route for a salesperson to visit every city exactly once and return to the starting city.

The given implementation uses permutations to examine all possible visiting orders and select the minimum-cost route.

**Approach:** Brute Force / Permutation

**Time Complexity:** O((V − 1)! × V)

**Space Complexity:** O(V)

## 4. Technologies Used

- **Programming Language:** Python
- **IDE:** Visual Studio Code
- **Version Control:** Git and GitHub
- **Concepts:** Dynamic Programming, Greedy Algorithms, Graph Theory, Recursion, Optimization and Complexity Analysis.

## 5. How to Execute the Programs

1. Download or clone the repository.
2. Install Python on your computer.
3. Open the project folder in Visual Studio Code.
4. Select the required Python program.
5. Open the terminal.
6. Execute the program using:

```bash
python filename.py
```

7. Enter the required input when prompted.
8. Observe the output displayed in the terminal.

## 6. Learning Outcomes

After completing these practical implementations, I gained knowledge of:

- Implementing Dynamic Programming techniques to solve optimization problems.
- Understanding the differences between BFS and DFS graph traversal.
- Applying Greedy Algorithms to solve Minimum Spanning Tree problems.
- Finding shortest paths between all pairs of vertices.
- Solving the Travelling Salesman Problem using permutations.
- Understanding algorithm efficiency through time and space complexity.
- Developing Python programming and debugging skills.
- Applying theoretical DAA concepts to practical problems.

## 7. Summary

This repository presents the practical implementation of important algorithms studied in Design and Analysis of Algorithms using Python.

The practicals cover different algorithmic approaches, including Dynamic Programming, Greedy Methods, Graph Traversal, and Brute Force Techniques.

The implementations demonstrate how algorithms can be applied to solve real-world computational problems such as resource allocation, matrix multiplication optimization, coin change, graph connectivity, network design, shortest-path calculation, and route optimization.

These programs also provide practical experience in accepting user inputs, processing data, applying algorithmic logic, and generating appropriate outputs.

## 8. Conclusion

Through these DAA practical exercises, I developed a strong understanding of various algorithm design techniques and their practical applications.

Implementing these algorithms in Python helped me understand how different approaches can be used to solve computational problems efficiently. I learned how Dynamic Programming reduces repeated computations, how Greedy Algorithms make optimal local choices, and how graph traversal techniques explore interconnected structures.

I also gained practical knowledge of optimization problems, Minimum Spanning Trees, shortest-path algorithms, and combinatorial problems.

Overall, these practical implementations improved my programming knowledge, analytical thinking, logical reasoning, and problem-solving abilities. They provided valuable hands-on experience in understanding algorithm efficiency and applying theoretical concepts to real-world problems.

**This repository represents my practical learning and implementation of Design and Analysis of Algorithms using Python.**

## 9. References

- Design and Analysis of Algorithms course materials.
- Python Official Documentation: https://docs.python.org/3/
- GeeksforGeeks – Algorithms and Data Structures: https://www.geeksforgeeks.org/
- Programiz – Python Programming Tutorials: https://www.programiz.com/python-programming

---

**Author:** Vadde Yeghnitha  
**Course:** B.Tech – CSE (AI & ML)  
**Subject:** Design and Analysis of Algorithms (DAA)  
**Programming Language:** Python



Sorting is one of the most fundamental operations in computer science, and selecting the appropriate algorithm depends on the size and characteristics of the input data. Bubble Sort, Selection Sort, and Insertion Sort are simple to understand and suitable for small datasets or educational purposes. Merge Sort offers consistent **O(n log n)** performance and is ideal for larger datasets, while Quick Sort is generally one of the fastest sorting algorithms in practice, although its worst-case complexity is **O(n²)**. By implementing and testing these algorithms, this project provides a clear understanding of their working principles, efficiency, and real-world applications.
