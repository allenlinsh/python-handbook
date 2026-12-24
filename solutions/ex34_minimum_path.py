"""Worked solution for 34 · Find the minimum path cost."""


def minimum_cost(grid):
    costs = [0] * len(grid[0])
    for row_index, row in enumerate(grid):
        for column, value in enumerate(row):
            if column == 0:
                costs[column] += value
            elif row_index == 0:
                costs[column] = costs[column - 1] + value
            else:
                costs[column] = min(costs[column], costs[column - 1]) + value
    return costs[-1]
