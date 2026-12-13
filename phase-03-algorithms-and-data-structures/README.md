# Phase 03 - Algorithms & Data Structures

This phase focuses on understanding the most important data structures and algorithms used in software engineering.

The goal is not only to implement them, but also to understand:

- Why they exist
- What problems they solve
- When they should be used
- Their time complexity
- Their real-world applications

---

# Topics Covered

## Time Complexity (Big O)

### Purpose

Measure how algorithm performance changes as input size grows.

### Quick Reference

| Complexity | Description |
|------------|-------------|
| O(1) | Constant |
| O(log n) | Logarithmic |
| O(n) | Linear |
| O(n log n) | Efficient sorting |
| O(n²) | Nested loops |

---

# Searching Algorithms

## Linear Search

Search every element sequentially.

### Complexity

```text
O(n)
```

---

## Binary Search

Repeatedly divides the search space in half.

### Requirement

```text
Sorted data
```

### Complexity

```text
O(log n)
```

---

# Sorting Algorithms

## Bubble Sort

```text
O(n²)
```

Simple but inefficient.

---

## Selection Sort

```text
O(n²)
```

Repeatedly places the minimum element.

---

## Insertion Sort

```text
O(n²)
```

Good for small datasets.

---

## Merge Sort

```text
O(n log n)
```

Uses Divide and Conquer.

---

## Quick Sort

```text
Average: O(n log n)
Worst:   O(n²)
```

Very common in practice.

---

## Heap Sort

```text
O(n log n)
```

Uses a Heap internally.

---

# Recursion

A function calling itself.

### Important Rule

Always have a base case.

### Common Applications

```text
Trees
Graphs
Backtracking
Merge Sort
```

---

# Stack

## Rule

```text
LIFO
Last In First Out
```

### Operations

```python
push()
pop()
peek()
```

### Use Cases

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

### Operations

```python
enqueue()
dequeue()
peek()
```

### Use Cases

```text
Print Queue
Task Queue
Breadth First Search (BFS)
Request Processing
```

---

# Linked List

Store data in nodes connected by references.

### Advantages

```text
Fast insertions
Fast deletions
Dynamic size
```

### Disadvantages

```text
Slow search
No direct indexing
```

### Use Cases

```text
Dynamic datasets
Frequent inserts/deletes
```

---

# Hash Table

Store key-value pairs.

### Example

```python
users["mehmet"]
```

### Complexity

```text
Average O(1)
```

### Use Cases

```text
User lookup
Caching
Mappings
Configuration storage
```

---

# Binary Search Tree (BST)

## Rule

```text
Left < Root < Right
```

### Advantages

```text
Ordered data
Efficient search
```

### Problem

Can become unbalanced.

Example:

```text
10
 \
  20
   \
    30
```

Performance can degrade to:

```text
O(n)
```

---

# AVL Tree

Self-balancing Binary Search Tree.

### Purpose

Maintain BST performance by automatically balancing the tree.

### Balance Factor

```text
Left Height - Right Height
```

Valid values:

```text
-1
0
1
```

### Rotations

#### LL (Left Left)

```text
Right Rotation
```

#### RR (Right Right)

```text
Left Rotation
```

#### LR (Left Right)

```text
Left Rotation
+
Right Rotation
```

#### RL (Right Left)

```text
Right Rotation
+
Left Rotation
```

### Benefit

Maintains:

```text
Search: O(log n)
Insert: O(log n)
Delete: O(log n)
```

---

# Graph

Represents relationships between entities.

### Structure

```text
Nodes + Edges
```

### Use Cases

```text
Maps
Networks
Social Media
Dependencies
```

---

# BFS

Breadth First Search

### Uses

```text
Queue
```

### Best For

```text
Shortest path in unweighted graphs
Level-order traversal
```

---

# DFS

Depth First Search

### Uses

```text
Stack
or
Recursion
```

### Best For

```text
Exploration
Tree traversal
Backtracking
```

---

# Heap

Stores data by priority.

### Max Heap

```text
Parent >= Children
```

### Min Heap

```text
Parent <= Children
```

### Important

```text
Not sorted
Not designed for searching
Designed for priorities
```

### Use Cases

```text
Task Scheduling
Operating Systems
Priority Systems
```

---

# Priority Queue

Built on top of a Heap.

### Purpose

Always process highest-priority item first.

### Use Cases

```text
Hospital Triage
CPU Scheduling
Task Managers
Game Events
```

---

# Trie

Tree structure optimized for prefix-based searching.

### Operations

```python
insert()
search()
starts_with()
```

### Use Cases

```text
Autocomplete
Search Suggestions
Dictionaries
IDE Code Completion
```

### Example

```text
ca
```

Returns:

```text
car
card
care
cat
```

---

# Quick Selection Guide

| Problem | Data Structure |
|----------|---------------|
| Browser Back Button | Stack |
| Print Queue | Queue |
| Username Lookup | Hash Table |
| Ordered Data | BST |
| Self-balancing Ordered Data | AVL Tree |
| Networks & Maps | Graph |
| Shortest Path (Unweighted) | BFS |
| Exploration | DFS |
| Highest Priority Item | Heap |
| Priority Processing | Priority Queue |
| Autocomplete | Trie |

---

# Key Takeaway

There is no universally best data structure.

The correct choice depends on the problem.

Ask:

```text
What problem am I solving?

Which data structure is designed for it?
```