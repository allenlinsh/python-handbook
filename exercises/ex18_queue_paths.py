"""18 · Find a shortest path

A directed graph maps each string node to its neighbors in a fixed order.
Return a path with the fewest edges, including the start and goal. Visit
neighbors in the listed order to break ties. Missing keys have no outgoing
edges. Return None for an unreachable goal and [start] when start == goal.

    shortest_path({"a": ["b"], "b": ["c"]}, "a", "c") == ["a", "b", "c"]

Predict the path if "a" also points directly to "c". Use a queue to visit
each reachable node at most once. Aim for O(V + E) time and O(V) extra space.

["a", "c"]

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-18

Reading: https://docs.python.org/3/library/collections.html#collections.deque
"""

from collections import deque


def shortest_path(graph, start, goal):
    if start == goal:
        return [start]
    search_queue = deque([start])
    history = {start: None}
    while len(search_queue) > 0:
        if goal not in history.keys():
            try:
                current_node = search_queue.popleft()
                destinations = graph[current_node]
            except:
                destinations = []
            for node in destinations:
                if node not in history.keys():
                    search_queue.append(node)
                    history[node] = current_node
        else:
            # found the goal
            break
    if goal not in history:
        return None

    path = [goal]
    while path[-1] != start:
        path.append(history[path[-1]])
    return list(reversed(path))
