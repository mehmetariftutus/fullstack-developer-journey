# Phase 03 - Algorithms & Data Structures

This phase focuses on understanding the fundamental algorithms and data structures used throughout software engineering, computer science, cybersecurity, operating systems, networking, databases, and AI systems.

The goal is not only to implement the structures, but to understand:

- What problem they solve
- When they should be used
- Their advantages and disadvantages
- Their real-world applications

---

# Time Complexity (Big O)

## Purpose

Big O is used to evaluate how algorithm performance changes as input size grows.

## Quick Reference

| Complexity | Meaning |
|------------|----------|
| O(1) | Constant |
| O(log n) | Logarithmic |
| O(n) | Linear |
| O(n log n) | Efficient sorting |
| O(n²) | Nested loops |

## Examples

```text
O(1)       -> Dictionary lookup
O(log n)   -> Binary Search
O(n)       -> Linear Search
O(n log n) -> Merge Sort
O(n²)      -> Bubble Sort
```

---

# Searching Algorithms

## Linear Search

### Purpose

Search each element one by one.

### Best For

```text
Small datasets
Unsorted data
```

### Complexity

```text
O(n)
```

---

## Binary Search

### Purpose

Repeatedly divide the search space in half.

### Requirements

```text
Sorted data
```

### Complexity

```text
O(log n)
```

### Best For

```text
Large sorted datasets
```

---

# Sorting Algorithms

## Bubble Sort

### Complexity

```text
O(n²)
```

### Notes

Easy to understand but inefficient.

---

## Insertion Sort

### Complexity

```text
O(n²)
```

### Notes

Efficient for very small datasets.

---

## Selection Sort

### Complexity

```text
O(n²)
```

### Notes

Find minimum and place it correctly.

---

## Merge Sort

### Complexity

```text
O(n log n)
```

### Notes

Uses Divide and Conquer.

---

## Quick Sort

### Complexity

```text
Average: O(n log n)
Worst:   O(n²)
```

### Notes

Very common and efficient in practice.

---

## Heap Sort

### Complexity

```text
O(n log n)
```

### Notes

Built using Heap data structure.

---

# Recursion

## Purpose

A function calling itself.

### Examples

```text
Factorial
Countdown
Tree Traversal
Merge Sort
```

### Important

Always define a base case.

---

# Stack

## Rule

```text
LIFO
Last In First Out
```

## Core Operations

```python
push()
pop()
peek()
```

## Best Use Cases

```text
Browser Back Button
Undo / Redo
Function Call Stack
Depth First Search (DFS)
```

---

# Queue

## Rule

```text
FIFO
First In First Out
```

## Core Operations

```python
enqueue()
dequeue()
peek()
```

## Best Use Cases

```text
Print Queue
Task Processing
Request Handling
Breadth First Search (BFS)
```

---

# Linked List

## Purpose

Store data in connected nodes.

## Structure

```text
Node
↓
Node
↓
Node
```

## Advantages

```text
Fast insertions
Fast deletions
Dynamic size
```

## Disadvantages

```text
Slow searching
No direct indexing
```

## Best Use Cases

```text
Frequent inserts and deletes
Dynamic collections
```

---

# Hash Table

## Purpose

Store key-value pairs.

## Example

```python
users["mehmet"]
```

## Advantages

```text
Very fast lookup
Very fast insertion
```

## Complexity

```text
Average O(1)
```

## Best Use Cases

```text
User lookup
Caching
Configuration data
Mappings
```

---

# Binary Search Tree (BST)

## Rule

```text
Left < Root < Right
```

## Advantages

```text
Ordered data
Efficient searching
```

## Best Use Cases

```text
Sorted data
Range queries
Ordered traversal
```

---

# Graph

## Purpose

Represent relationships and connections.

## Examples

```text
Road Maps
Computer Networks
Social Networks
Dependencies
```

## Structure

```text
Nodes + Edges
```

---

# Breadth First Search (BFS)

## Uses

```text
Queue
```

## Best For

```text
Shortest path in unweighted graphs
Level-order traversal
```

---

# Depth First Search (DFS)

## Uses

```text
Stack
```

or recursion.

## Best For

```text
Exploration
Path finding
Tree traversal
Backtracking
```

---

# Heap

## Purpose

Quick access to highest or lowest priority item.

## Types

### Max Heap

```text
Parent >= Children
```

### Min Heap

```text
Parent <= Children
```

## Important

```text
A Heap is NOT sorted.
A Heap is NOT optimized for searching.
```

## Best Use Cases

```text
Task Scheduling
Priority Systems
Operating Systems
Event Processing
```

---

# Priority Queue

## Built Using

```text
Heap
```

## Purpose

Always process highest-priority item first.

## Example

```text
Hospital Triage
CPU Scheduling
Game Events
Job Scheduling
```

---

# Trie

## Purpose

Efficient prefix searching.

## Example

```text
car
card
care
cat
```

Shared prefixes are stored once.

## Core Operations

```python
insert()
search()
starts_with()
```

## Best Use Cases

```text
Autocomplete
Search Suggestions
Dictionaries
IDE Code Suggestions
```

## Why Not Hash Table?

Hash Tables are good for:

```text
Exact lookup
```

Tries are good for:

```text
Prefix lookup
```

Example:

```text
ca
```

↓

```text
car
card
care
cat
```

---

# Quick Selection Guide

| Problem | Best Data Structure |
|----------|-------------------|
| Browser Back Button | Stack |
| Print Queue | Queue |
| Username Lookup | Hash Table |
| Ordered Data | BST |
| Networks & Maps | Graph |
| Shortest Path (Basic) | BFS |
| Exploration | DFS |
| Highest Priority Item | Heap |
| Priority Processing | Priority Queue |
| Autocomplete | Trie |

---

# Key Takeaway

There is no "best" data structure.

The correct data structure depends on the problem being solved.

As a software engineer, the most important skill is knowing:

```text
What problem am I solving?

Which data structure is designed for that problem?
```