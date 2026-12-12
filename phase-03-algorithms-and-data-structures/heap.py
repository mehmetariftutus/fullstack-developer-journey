class MaxHeap:
    def __init__(self):
        self.heap = []

    def insert(self, value):
        self.heap.append(value)
        self.heapify_up()

    def heapify_up(self):
        index = len(self.heap) - 1

        while index > 0:
            parent = (index - 1) // 2

            if self.heap[index] > self.heap[parent]:
                self.heap[index], self.heap[parent] = (
                    self.heap[parent],
                    self.heap[index]
                )

                index = parent
            else:
                break

    def extract_max(self):
        if not self.heap:
            return None

        if len(self.heap) == 1:
            return self.heap.pop()

        max_value = self.heap[0]

        self.heap[0] = self.heap[-1]
        self.heap.pop()

        self.heapify_down()

        return max_value

    def heapify_down(self):
        index = 0

        while True:
            left = 2 * index + 1
            right = 2 * index + 2

            largest = index

            if (
                left < len(self.heap)
                and self.heap[left] > self.heap[largest]
            ):
                largest = left

            if (
                right < len(self.heap)
                and self.heap[right] > self.heap[largest]
            ):
                largest = right

            if largest != index:
                self.heap[index], self.heap[largest] = (
                    self.heap[largest],
                    self.heap[index]
                )

                index = largest
            else:
                break

heap = MaxHeap()

heap.insert(100)
heap.insert(50)
heap.insert(120)
heap.insert(20)

print(heap.heap)

print(heap.extract_max())

print(heap.heap)