from exercises.ex34_minimum_path import minimum_cost


def test_include_both_endpoints():
    assert minimum_cost([[6]]) == 6
    assert minimum_cost([[3, 0, 5]]) == 8
    assert minimum_cost([[2], [-4], [1]]) == -1


def test_cheapest_next_cell_can_lead_to_an_expensive_path():
    grid = [[1, 1, 9], [2, 9, 1], [1, 1, 1]]
    assert minimum_cost(grid) == 6


def test_negative_cost_and_unchanged_input():
    grid = [[1, 2, -2], [4, 1, 3]]
    assert minimum_cost(grid) == 4
    assert grid == [[1, 2, -2], [4, 1, 3]]


def test_only_right_and_down_moves():
    assert minimum_cost([[1, 8], [7, 1]]) == 9


def test_many_equally_cheap_paths():
    class Grid(list):
        reads = 0

        def __getitem__(self, index):
            self.reads += 1
            assert self.reads <= 1000, "Reuse the cost of reaching each cell."
            return super().__getitem__(index)

    grid = Grid([[1] * 12 for _ in range(8)])
    assert minimum_cost(grid) == 19
