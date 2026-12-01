"""Worked solution for 18 · Find a shortest path."""

from collections import deque


def shortest_path(graph, start, goal):
    pending = deque([start])
    parent = {start: None}
    while pending:
        node = pending.popleft()
        if node == goal:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            path.reverse()
            return path
        for neighbor in graph.get(node, ()):
            if neighbor not in parent:
                parent[neighbor] = node
                pending.append(neighbor)
    return None
