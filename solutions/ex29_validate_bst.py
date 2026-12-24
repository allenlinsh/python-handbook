"""Worked solution for 29 · Validate a binary search tree."""


def is_bst(root):
    def valid(node, lower, upper):
        if node is None:
            return True
        if lower is not None and node.value <= lower:
            return False
        if upper is not None and node.value >= upper:
            return False
        return valid(node.left, lower, node.value) and valid(node.right, node.value, upper)

    return valid(root, None, None)
