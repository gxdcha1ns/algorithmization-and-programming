class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_valid_bst(root):
    def check(node, lower, upper):
        if node is None:
            return True
        if lower is not None and node.value <= lower:
            return False
        if upper is not None and node.value >= upper:
            return False

        return check(node.left, lower, node.value) and check(node.right, node.value, upper)

    return check(root, None, None)


if __name__ == "__main__":
    root = TreeNode(10, TreeNode(5), TreeNode(15))
    print("Чи є дерево коректним BST:", is_valid_bst(root))