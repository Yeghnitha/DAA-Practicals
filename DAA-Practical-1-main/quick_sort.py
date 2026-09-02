import time

# Partition Function
def partition(arr, low, high):
    pivot = arr[high]  # Choose last element as pivot
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


# Quick Sort Function
def quick_sort(arr, low, high):
    if low < high:
        pi = partition(arr, low, high)

        quick_sort(arr, low, pi - 1)
        quick_sort(arr, pi + 1, high)


# User Input
n = int(input("Enter the number of elements: "))

arr = []
print("Enter the elements:")
for i in range(n):
    arr.append(int(input()))

# Measure Execution Time
start_time = time.perf_counter()

quick_sort(arr, 0, n - 1)

end_time = time.perf_counter()

# Output
print("\nSorted Array:", arr)
print("Execution Time: {:.10f} seconds".format(end_time - start_time))

# Time Complexity
print("\nTime Complexity:")
print("Best Case   : O(n log n)")
print("Average Case: O(n log n)")
print("Worst Case  : O(n²)")
print("Space Complexity:")
print("Best/Average: O(log n)")
print("Worst       : O(n)")