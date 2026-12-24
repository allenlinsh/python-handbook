"""30 · Count connected components

An undirected graph maps each node name to its list of neighbors. Every
node is a key and each edge appears in both directions. A component is a
group of nodes connected by paths, with no path to any node outside it.

    graph = {"a": ["b"], "b": ["a"], "c": []}
    assert count_components(graph) == 2

Predict the count after connecting b and c. Use depth-first search with
an explicit stack. Handle loops and repeated neighbors. Leave the input
unchanged. For V nodes and E edges, aim for O(V + E) time and O(V)
extra space.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-30

Reading: https://docs.python.org/3/tutorial/datastructures.html#using-lists-as-stacks
"""


def count_components(graph):
    raise NotImplementedError("Count the separate groups of connected nodes.")
