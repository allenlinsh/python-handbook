"""28 · Measure the depth of a binary tree

A TreeNode has a value and two optional children, left and right. Return
the number of nodes on the longest path from the root to a leaf. A leaf
has no children. An empty tree has depth 0. Leave the tree unchanged.

    root = TreeNode(4, TreeNode(2), TreeNode(9))
    assert tree_depth(root) == 2

Predict the depth after assigning root.left.right = TreeNode(3).
Use recursion. Assume the height fits Python's recursion limit.
Aim for O(n) time and O(h) space for a tree of height h.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-28

Reading: https://docs.python.org/3/tutorial/controlflow.html#defining-functions
"""


class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def tree_depth(root):
    raise NotImplementedError("Count the nodes on the longest root-to-leaf path.")
