from heap import MaxHeap

class PriorityQueue:
    def __init__(self):
        self.heap = MaxHeap()
    def enqueue(self, priority):
        self.heap.insert(priority)
    def dequeue(self):
        return self.heap.extract_max()

pq = PriorityQueue()

pq.enqueue(10)
pq.enqueue(100)
pq.enqueue(20)
pq.enqueue(500)
pq.enqueue(5)

print(pq.dequeue())
print(pq.dequeue())
print(pq.dequeue())
print(pq.dequeue())
print(pq.dequeue())