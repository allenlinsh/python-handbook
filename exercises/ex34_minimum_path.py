"""34 · Find the minimum path cost

Start at the top left of a nonempty rectangular grid of integer costs.
Move only right or down to the bottom right. Return the smallest possible
sum, counting both endpoints. Costs may be negative. Leave the grid intact.

    grid = [[1, 2, 8], [4, 1, 3]]
    assert minimum_cost(grid) == 7

Predict the result if the 8 becomes -2. Use dynamic programming to
compute the cost of reaching each cell once. For r rows and c columns,
aim for O(r * c) time and O(c) extra space.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-34

Reading: https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions
"""


def minimum_cost(grid):
    raise NotImplementedError("Return the least cost of crossing the grid.")
