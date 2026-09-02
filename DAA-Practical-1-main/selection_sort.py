import time

# Selection Sort Function
def selection_sort(arr):
    n = len(arr)

    for i in range(n):
        min_index = i

        # Find the index of the minimum element
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j

        # Swap the found minimum element with the first unsorted element
        arr[i], arr[min_index] = arr[min_index], arr[i]

    return arr


# User Input
n = int(input("Enter the number of elements: "))

arr = []
print("Enter the elements:")
for i in range(n):
    arr.append(int(input()))

# Measure Execution Time
start_time = time.perf_counter()

sorted_array = selection_sort(arr)

end_time = time.perf_counter()

# Output
print("\nSorted Array:", sorted_array)
print("Execution Time: {:.10f} seconds".format(end_time - start_time))

# Time Complexity
print("\nTime Complexity:")
print("Best Case   : O(n²)")
print("Average Case: O(n²)")
print("Worst Case  : O(n²)")
print("Space Complexity: O(1)")