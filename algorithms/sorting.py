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


print(merge_sort([5, 3, 8, 1, 2]))
