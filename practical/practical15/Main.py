from collections import deque


class TreeNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        def add(node):
            if node is None:
                return TreeNode(key)

            if key < node.key:
                node.left = add(node.left)
            elif key > node.key:
                node.right = add(node.right)

            return node

        self.root = add(self.root)

    def search(self, key):
        node = self.root

        while node is not None:
            if key == node.key:
                return True
            if key < node.key:
                node = node.left
            else:
                node = node.right

        return False

    def inorder(self):
        result = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            result.append(node.key)
            visit(node.right)

        visit(self.root)
        return result

    def preorder(self):
        result = []

        def visit(node):
            if node is None:
                return
            result.append(node.key)
            visit(node.left)
            visit(node.right)

        visit(self.root)
        return result

    def postorder(self):
        result = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            visit(node.right)
            result.append(node.key)

        visit(self.root)
        return result

    def level_order(self):
        if self.root is None:
            return []

        result = []
        queue = deque([self.root])

        while queue:
            node = queue.popleft()
            result.append(node.key)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        return result

    def height(self):
        def count_levels(node):
            if node is None:
                return 0
            return 1 + max(count_levels(node.left), count_levels(node.right))

        return count_levels(self.root)


if __name__ == "__main__":
    tree = BST()

    for key in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
        tree.insert(key)

    print("Ключ 6 знайдено:", tree.search(6))
    print("Ключ 5 знайдено:", tree.search(5))
    print("Центричний обхід:", tree.inorder())
    print("Прямий обхід:", tree.preorder())
    print("Зворотний обхід:", tree.postorder())
    print("Обхід ушир:", tree.level_order())
    print("Висота дерева (кількість рівнів):", tree.height())