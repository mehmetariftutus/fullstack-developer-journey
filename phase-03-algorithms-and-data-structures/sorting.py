# O(1)    -> Index access
# O(log n)-> Binary Search
# O(n)    -> Linear Search
# O(n²)   -> Bubble Sort
# O(n log n) -> Merge Sort
# Bubble Sort
# Time Complexity: O(n²)
# Space Complexity: O(1)
def bubble_sort(numbers):
    for i in range (len(numbers)):
        for j in range (len(numbers) - 1):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    return numbers

# Insertion Sort
# Time Complexity: O(n²)
# Space Complexity: O(1)
# Steps:
# 1. Assume the first element is already sorted.
# 2. Pick the next element (key).
# 3. Compare key with elements on its left.
# 4. Shift larger elements one position to the right.
# 5. Insert key into its correct position.
# 6. Repeat until the end of the list.
def insertion_sort(numbers):
    # Start from the second element
    for i in range(1, len(numbers)):
        # Current element to be inserted
        key = numbers[i]
        # Index of the last element in the sorted part
        j = i - 1
         # Move elements greater than key one position right
        while j >= 0 and numbers[j] > key:
            numbers[j + 1] = numbers[j]
            j -= 1 

        numbers[j + 1] = key
    return numbers

# Selection Sort
# Time Complexity: O(n²)
# Space Complexity: O(1)
#
# Steps:
# 1. Assume the current position contains the smallest value.
# 2. Search the remaining unsorted part of the list.
# 3. Find the actual smallest value.
# 4. Swap it with the current position.
# 5. Repeat for the next position.

def selection_sort(numbers):
    for i in range(len(numbers)):
        min_index = i

        for j in range(i + 1, len(numbers)):
            if numbers[j] < numbers[min_index]:
                min_index = j

        numbers[i], numbers[min_index] = (
            numbers[min_index],
            numbers[i]
        )

    return numbers

# Quick Sort
# Average Time Complexity: O(n log n)
# Worst Case Time Complexity: O(n²)
# Space Complexity: O(n)
#
# Steps:
# 1. Choose a pivot element.
# 2. Create three lists:
#    - smaller than pivot
#    - equal to pivot
#    - greater than pivot
# 3. Recursively sort smaller and greater lists.
# 4. Combine results.


# Merge Sort
# Time Complexity: O(n log n)
# Space Complexity: O(n)
#
# Steps:
# 1. If list contains 0 or 1 element, return it.
# 2. Split the list into two halves.
# 3. Recursively sort both halves.
# 4. Merge the sorted halves.
# 5. Return merged sorted list.
def merge_sort(numbers):
        # Base case
        if len(numbers) <= 1:
            return numbers
        # Find middle point
        mid = len(numbers)//2
        # Divide
        left = merge_sort(numbers[:mid])
        right = merge_sort(numbers[mid:])
        # Merge sorted halves
        return merge(left, right)
def merge(left, right):
    # Result list
    result = []
    # Pointers for both lists
    i = 0
    j = 0
    # Compare elements and append smaller one
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Add remaining elements from left list
    while i < len(left):
        result.append(left[i])
        i += 1
    # Add remaining elements from right list
    while j < len(right):
        result.append(right[j])
        j += 1

    return result
def quick_sort(numbers):
    # Base case
    if len(numbers) <= 1:
        return numbers

    # Choose pivot
    pivot = numbers[0]

    # Partition
    smaller = [num for num in numbers if num < pivot]
    equal = [num for num in numbers if num == pivot]
    greater = [num for num in numbers if num > pivot]

    # Recursively sort and combine
    return (
        quick_sort(smaller)
        + equal
        + quick_sort(greater)
    )

# Heap Sort
# Time Complexity: O(n log n)
# Space Complexity: O(1)
#
# Steps:
# 1. Build a max heap.
# 2. Move the largest element (root) to the end.
# 3. Rebuild the heap.
# 4. Repeat until sorted.

def heapify(numbers, n, i):
    largest = i

    left = 2 * i + 1
    right = 2 * i + 2

    if left < n and numbers[left] > numbers[largest]:
        largest = left

    if right < n and numbers[right] > numbers[largest]:
        largest = right

    if largest != i:
        numbers[i], numbers[largest] = (
            numbers[largest],
            numbers[i]
        )

        heapify(numbers, n, largest)


def heap_sort(numbers):
    n = len(numbers)

    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(numbers, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        numbers[0], numbers[i] = (
            numbers[i],
            numbers[0]
        )

        heapify(numbers, i, 0)

    return numbers

