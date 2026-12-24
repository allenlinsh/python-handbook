"""29 · Validate a binary search tree

Use the TreeNode from exercise 28 with integer values. Return True if
every node has strictly smaller values in its entire left subtree and
strictly larger values in its entire right subtree. An empty tree is
valid. Leave the tree unchanged.

    from exercises.ex28_tree_depth import TreeNode
    root = TreeNode(8, TreeNode(4), TreeNode(12))
    assert is_bst(root)

Predict the result after assigning root.right.left = TreeNode(6).
Assume the height fits Python's recursion limit. Aim for O(n) time
and O(h) space for a tree of height h.

Check your prediction:
https://github.com/allenlinsh/python-handbook/blob/main/warmups.md#exercise-29

Reading: https://docs.python.org/3/reference/expressions.html#comparisons
"""


def is_bst(root):
    raise NotImplementedError("Check the ordering rule throughout the tree.")
