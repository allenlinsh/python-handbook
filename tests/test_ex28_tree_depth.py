from exercises.ex28_tree_depth import TreeNode, tree_depth


def test_empty_and_leaf():
    assert tree_depth(None) == 0
    assert tree_depth(TreeNode(0)) == 1


def test_longer_left_branch():
    left = TreeNode(2, right=TreeNode(3))
    root = TreeNode(4, left, TreeNode(9))
    assert tree_depth(root) == 3
    assert root.left is left and left.right.value == 3


def test_only_right_children():
    assert tree_depth(TreeNode(1, right=TreeNode(1, right=TreeNode(1)))) == 3


def test_longest_path_changes_direction():
    right = TreeNode(5, TreeNode(7, right=TreeNode(4)))
    assert tree_depth(TreeNode(2, TreeNode(3), right)) == 4
