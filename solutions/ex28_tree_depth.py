"""Worked solution for 28 · Measure the depth of a binary tree."""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def tree_depth(root):
    if root is None:
        return 0
    return 1 + max(tree_depth(root.left), tree_depth(root.right))
