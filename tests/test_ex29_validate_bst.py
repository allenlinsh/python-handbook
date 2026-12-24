from exercises.ex28_tree_depth import TreeNode
from exercises.ex29_validate_bst import is_bst


def test_empty_and_single():
    assert is_bst(None) is True
    assert is_bst(TreeNode(0)) is True


def test_valid_with_negative_and_large_values():
    left = TreeNode(-3, TreeNode(-10**30), TreeNode(-1))
    root = TreeNode(0, left, TreeNode(10**30))
    assert is_bst(root) is True
    assert root.left is left and left.right.value == -1


def test_ancestor_lower_bound():
    assert is_bst(TreeNode(8, right=TreeNode(12, TreeNode(6)))) is False


def test_ancestor_upper_bound():
    assert is_bst(TreeNode(8, TreeNode(4, right=TreeNode(9)))) is False


def test_strict_order():
    assert is_bst(TreeNode(5, TreeNode(5))) is False
    assert is_bst(TreeNode(5, right=TreeNode(8, TreeNode(5)))) is False
