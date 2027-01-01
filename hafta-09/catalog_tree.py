class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class Tree:
    def __init__(self):
        self.root = None

    def add(self, key):
        if not 1 <= key <= 2_147_483_647:
            raise ValueError("key")
        if self.root is None:
            self.root = Node(key)
            return True
        node = self.root
        while True:
            if key == node.key:
                return False
            if key < node.key:
                if node.left is None:
                    node.left = Node(key)
                    return True
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(key)
                    return True
                node = node.right

    def height(self):
        def measure(node):
            if node is None:
                return -1
            return 1 + max(measure(node.left), measure(node.right))

        return measure(self.root)

    def between(self, lo, hi):
        keys = []

        def visit(node):
            if node is None:
                return 0
            count = 1
            if lo < node.key:
                count += visit(node.left)
            if lo <= node.key <= hi:
                keys.append(node.key)
            if node.key < hi:
                count += visit(node.right)
            return count

        visits = visit(self.root) if lo <= hi else 0
        return keys, visits


if __name__ == "__main__":
    for order in ([4, 2, 6, 1, 3, 5, 7], range(1, 8)):
        tree = Tree()
        for key in order:
            tree.add(key)
        print(tree.height())
        for lo, hi in ((1, 7), (3, 5), (6, 7), (1, 1)):
            keys, visits = tree.between(lo, hi)
            print(visits, *keys)
