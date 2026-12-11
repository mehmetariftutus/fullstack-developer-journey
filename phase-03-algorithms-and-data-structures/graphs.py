# Breadth First Search (BFS)
# Uses Queue (FIFO)
# Time Complexity: O(V + E)

def bfs(graph, start):
    visited = set()
    queue = [start]

    while queue:
        current = queue.pop(0)

        if current not in visited:
            print(current)

            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    queue.append(neighbor)

def dfs(graph, start):
    visited = set()
    stack = [start]

    while stack:
        current = stack.pop()

        if current not in visited:
            print(current)

            visited.add(current)

            for neighbor in graph[current]:
                if neighbor not in visited:
                    stack.append(neighbor)

graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C"]
}

dfs(graph, "A")