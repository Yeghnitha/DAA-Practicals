import time

size = int(input("Enter the number of elements: "))

numbers = []

print("Enter the elements:")
for i in range(size):
    value = int(input())
    numbers.append(value)

target = int(input("Enter the element to search: "))

start = time.perf_counter()

index = -1

for i in range(size):
    if numbers[i] == target:
        index = i
        break

end = time.perf_counter()

print("\n----- Linear Search -----")

if index != -1:
    print(f"Element found at position {index + 1}")
else:
    print("Element not found")

print(f"Execution Time: {end - start:.10f} seconds")

print("\nTime Complexities:")
print("Best Case    : O(1)")
print("Average Case : O(n)")
print("Worst Case   : O(n)")

