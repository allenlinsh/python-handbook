from exercises.ex30_components import count_components


def test_empty_and_isolated():
    assert count_components({}) == 0
    assert count_components({"a": [], "b": [], "c": []}) == 3


def test_separate_groups_and_repeated_neighbors():
    graph = {"a": ["b", "b"], "x": ["x"], "b": ["a", "a"], "z": ["y"], "y": ["z"]}
    assert count_components(graph) == 3
    assert graph["a"] == ["b", "b"] and graph["x"] == ["x"]


def test_cycle_and_isolated_node():
    graph = {"a": ["b", "c"], "b": ["a", "c"], "c": ["b", "a"], "d": []}
    assert count_components(graph) == 2


def test_long_chain():
    graph = {str(i): [] for i in range(2000)}
    for i in range(1, len(graph)):
        graph[str(i - 1)].append(str(i))
        graph[str(i)].append(str(i - 1))
    assert count_components(graph) == 1
