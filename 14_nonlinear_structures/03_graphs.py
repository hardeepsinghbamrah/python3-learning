"""
Stage 14 — Graphs (BFS & DFS)
Run: python3 14_nonlinear_structures/03_graphs.py

Topics:
- A GRAPH is a set of NODES (vertices) connected by EDGES. Unlike a tree it can
  have cycles and any node can connect to any other.
- Directed vs undirected; weighted vs unweighted.
- Representation: an ADJACENCY LIST = dict mapping each node -> list of neighbours.
  (Compact for sparse graphs; the common choice.)
- Two fundamental traversals:
    BFS (Breadth-First) - explore level by level, uses a QUEUE.
                          Finds the SHORTEST path (fewest edges) in an unweighted graph.
    DFS (Depth-First)   - go as deep as possible first, uses a STACK / recursion.
- Both must track VISITED nodes or they loop forever on cycles.
"""

from collections import deque

# --- Examples ---

# Adjacency list. A--B, A--C, B--D, C--D, D--E
graph = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D"],
}

# BFS — uses a queue; visits nearest nodes first.
def bfs(graph, start):
    visited = set([start])
    order = []
    queue = deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(neighbour)
    return order

print(bfs(graph, "A"))     # e.g. ['A', 'B', 'C', 'D', 'E']

# DFS — recursive; goes deep before wide.
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    order = [start]
    for neighbour in graph[start]:
        if neighbour not in visited:
            order += dfs(graph, neighbour, visited)
    return order

print(dfs(graph, "A"))     # e.g. ['A', 'B', 'D', 'C', 'E']


# --- TODO 1 ---
# Write add_edge(graph, u, v) that adds an UNDIRECTED edge: u gets v as a neighbour
# AND v gets u. Use it to build the graph above from an empty dict.

# --- TODO 2 ---
# Write has_path(graph, start, goal) that returns True if you can reach `goal` from
# `start`. Adapt BFS or DFS — stop early when you find the goal.

# --- TODO 3 ---
# Write dfs_iterative(graph, start) using an explicit STACK (a list) instead of
# recursion. Compare the visiting order with the recursive dfs() above.

# --- TODO 4 (challenge) ---
# Extend BFS to return the SHORTEST path (list of nodes) from start to goal, not
# just the visit order. Hint: remember each node's parent as you discover it.
