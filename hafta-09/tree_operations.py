"""Uçlar, komşular ve silme. Ekleme ile aralık sorgusu catalog_tree.py dosyasındadır."""
from catalog_tree import Tree


def leftmost(node):
    while node.left is not None:
        node = node.left
    return node


class NavigableTree(Tree):
    def minimum(self):
        return None if self.root is None else leftmost(self.root).key

    def maximum(self):
        node = self.root
        if node is None:
            return None
        while node.right is not None:
            node = node.right
        return node.key

    def successor(self, key):
        node, best = self.root, None
        while node is not None:
            if key < node.key:
                best = node.key
                node = node.left
            else:
                node = node.right
        return best

    def predecessor(self, key):
        node, best = self.root, None
        while node is not None:
            if node.key < key:
                best = node.key
                node = node.right
            else:
                node = node.left
        return best

    def remove(self, key):
        found = False

        def delete(node, target):
            nonlocal found
            if node is None:
                return None
            if target < node.key:
                node.left = delete(node.left, target)
            elif node.key < target:
                node.right = delete(node.right, target)
            else:
                found = True
                if node.left is None:
                    return node.right
                if node.right is None:
                    return node.left
                node.key = leftmost(node.right).key
                node.right = delete(node.right, node.key)
            return node

        self.root = delete(self.root, key)
        return found


def overlaps(booked, start, end):
    """booked: çakışmayan [başlangıç, bitiş) randevuları, başlangıçtan bitişe sözlük."""
    starts = NavigableTree()
    for key in booked:
        starts.add(key)
    before = starts.predecessor(end)
    return before is not None and booked[before] > start


def preorder(node):
    return [] if node is None else [node.key, *preorder(node.left), *preorder(node.right)]


if __name__ == "__main__":
    tree = NavigableTree()
    for number in (4, 2, 6, 1, 3, 5, 7):
        tree.add(number)
    print(tree.minimum(), tree.maximum())
    print(tree.successor(4), tree.predecessor(4), tree.successor(7))
    print(*tree.between(1, 7)[0])
    for number in (1, 2, 4):
        tree.remove(number)
        print(*tree.between(1, 7)[0])
    print(*preorder(tree.root))
