# Bubble Sort
# Time Complexity: O(n²)
# Space Complexity: O(1)

def bubble_sort(numbers):
    for i in range (len(numbers)):
        for j in range (len(numbers) - 1):
            if numbers[j] > numbers[j+1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

numbers = [5, 3, 8, 1, 2]

bubble_sort(numbers)

print(numbers)


