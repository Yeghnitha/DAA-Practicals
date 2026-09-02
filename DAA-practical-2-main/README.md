## Linear Search and Binary Search overview

## Aim

To implement Linear Search and Binary Search algorithms in Python and compare their performance based on execution time and time complexity.

## Introduction

Searching is the process of finding a specific element in a collection of data. Two common searching algorithms are Linear Search and Binary Search. Linear Search checks each element one by one until the target is found, whereas Binary Search repeatedly divides a sorted array into halves to locate the target element more efficiently.

## Linear Search

Linear Search starts from the first element of the array and compares each element with the target value. If the target is found, its position is returned; otherwise, the search continues until the end of the array.

### Time Complexity

* Best Case: **O(1)**
* Average Case: **O(n)**
* Worst Case: **O(n)**

### Space Complexity

* **O(1)**

### Advantages

* Easy to understand and implement.
* Works on both sorted and unsorted arrays.
* Suitable for small datasets.

### Disadvantages

* Slow for large datasets.
* Requires checking each element one by one.

---

## Binary Search

Binary Search works only on a sorted array. It compares the target element with the middle element of the array. If they are equal, the search ends. Otherwise, it continues searching in either the left or right half of the array until the element is found or the search space becomes empty.

### Time Complexity

* Best Case: **O(1)**
* Average Case: **O(log n)**
* Worst Case: **O(log n)**

### Space Complexity

* Iterative Binary Search: **O(1)**
* Recursive Binary Search: **O(log n)**

### Advantages

* Much faster than Linear Search for large datasets.
* Efficient because it reduces the search space by half in every step.
* Suitable for searching in large sorted datasets.

### Disadvantages

* Works only on sorted arrays.
* Slightly more difficult to implement than Linear Search.

---

## Applications

**Linear Search**

* Searching in small datasets.
* Searching in unsorted arrays.
* Simple lookup operations.

**Binary Search**

* Searching in sorted databases.
* Dictionary and phone book searches.
* Library management systems.
* Large sorted datasets.

---

## Conclusion

Linear Search is simple and effective for small or unsorted datasets but becomes inefficient for large amounts of data because it checks each element sequentially. Binary Search is much more efficient for sorted datasets, as it reduces the search space by half in every step, resulting in faster execution. Therefore, Binary Search is preferred for large sorted datasets, while Linear Search is suitable for smaller or unsorted collections.

