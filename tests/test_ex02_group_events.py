from exercises.ex02_group_events import group_events


def test_empty_input():
    assert group_events([]) == {}


def test_first_appearance_order():
    events = [("west", "9"), ("east", "3"), ("west", "2"), ("north", "1")]
    grouped = group_events(iter(events))
    assert isinstance(grouped, dict)
    assert list(grouped) == ["west", "east", "north"], "Keep workspaces in the order they first appeared."
    assert grouped["west"] == ["9", "2"], "Keep each workspace's input order."
    assert grouped["east"] == ["3"]
    assert grouped["north"] == ["1"]


def test_nonadjacent_duplicate_within_workspace():
    events = [("west", "4"), ("east", "9"), ("west", "6"), ("west", "4")]
    expected = {"west": ["4", "6"], "east": ["9"]}
    assert group_events(events) == expected, "Keep only the first occurrence of an ID within a workspace."


def test_same_id_in_different_workspaces():
    events = [("west", "4"), ("east", "4"), ("east", "4")]
    expected = {"west": ["4"], "east": ["4"]}
    assert group_events(events) == expected, "An ID in one workspace must not remove it from another."
