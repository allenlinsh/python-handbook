import unittest

from exercises.ex02_group_events import group_events


class GroupEventsTests(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(group_events([]), {})

    def test_first_appearance_order(self):
        events = [("west", "9"), ("east", "3"), ("west", "2"), ("north", "1")]
        grouped = group_events(iter(events))
        self.assertIsInstance(grouped, dict)
        self.assertEqual(list(grouped), ["west", "east", "north"],
                         "Keep workspaces in the order they first appeared.")
        self.assertEqual(grouped["west"], ["9", "2"], "Keep each workspace's input order.")
        self.assertEqual(grouped["east"], ["3"])
        self.assertEqual(grouped["north"], ["1"])

    def test_nonadjacent_duplicate_within_workspace(self):
        events = [("west", "4"), ("east", "9"), ("west", "6"), ("west", "4")]
        self.assertEqual(group_events(events), {"west": ["4", "6"], "east": ["9"]},
                         "Keep only the first occurrence of an ID within a workspace.")

    def test_same_id_in_different_workspaces(self):
        events = [("west", "4"), ("east", "4"), ("east", "4")]
        self.assertEqual(group_events(events), {"west": ["4"], "east": ["4"]},
                         "An ID in one workspace must not remove it from another.")


if __name__ == "__main__":
    unittest.main()
