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

# Conclusion

Sorting is one of the most fundamental operations in computer science, and selecting the appropriate algorithm depends on the size and characteristics of the input data. Bubble Sort, Selection Sort, and Insertion Sort are simple to understand and suitable for small datasets or educational purposes. Merge Sort offers consistent **O(n log n)** performance and is ideal for larger datasets, while Quick Sort is generally one of the fastest sorting algorithms in practice, although its worst-case complexity is **O(n²)**. By implementing and testing these algorithms, this project provides a clear understanding of their working principles, efficiency, and real-world applications.
