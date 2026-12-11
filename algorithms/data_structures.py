# Stack
# Last In First Out (LIFO)

class Stack:
    def __init__(self):
        self.items = []
    def push(self, item):
        self.items.append(item)
    def pop(self):
        return self.items.pop()
    def peek(self):
        return self.items[-1]
    def is_empty(self):
        return not self.items
    def size(self):
        return len(self.items)

# Queue
# First In First Out (FIFO)

class Queue:
    def __init__(self):
        self.items = []

    def enqueue(self, item):
        return self.items.append(item)

    def dequeue(self):
        return self.items.pop(0)

    def peek(self):
        return self.items[0]

    def is_empty(self):
        return not self.items

    def size(self):
        return len(self.items)

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    def display(self):
        current = self.head
        while current:
            print(current.data)
            current = current.next

    def size(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next

        return count
    def find(self,data):
        current = self.head

        while current:
            if current.data == data :
                return True

            current = current.next

        return False
    def delete(self,data):
        current = self.head
        previous = None

        while current:
            if current.data == data:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

class HashTable:
    def __init__(self):
        self.table = [[] for _ in range(10)]
    def hash_function(self, key):
        return len(key) % len(self.table)
    def insert(self, key, value):
        index = self.hash_function(key)
        self.table[index].append((key, value))
    def get(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]
        for key_, value in bucket:
            if key_ == key:
                return value
        return None
    def delete(self, key):
        index = self.hash_function(key)
        bucket = self.table[index]
        for i, (key_, value) in enumerate(bucket):
            if key_ == key:
                bucket.pop(i)
                return True
        return False

class TreeNode:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

class BinarySearchTree:
    def __init__(self):
        self.root = None
    def insert(self, data):
        new_node = TreeNode(data)

        if self.root is None:
            self.root = new_node
            return

        current = self.root

        while True:

            if data < current.data:

                if current.left is None:
                    current.left = new_node
                    return

                current = current.left

            else:

                if current.right is None:
                    current.right = new_node
                    return

                current = current.right
    def find(self, data):
        current = self.root
        while current:
            if current.data == data:
                return True
            elif data < current.data:
                current = current.left
            elif data > current.data:
                current = current.right
        return False



tree = BinarySearchTree()

tree.insert(30)
tree.insert(20)
tree.insert(40)
tree.insert(10)
tree.insert(25)