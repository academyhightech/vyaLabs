"""Seçmeli: AVL ağacından silme. Onarım köke kadar sürebilir."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from avl import balance, height, inorder, insert, left, right, update


def repair(node, trace):
    """Silmede ağır çocuk dengede olabilir. Bu durumda da tek dönüş yeterlidir."""
    update(node)
    if balance(node) > 1:
        if balance(node.left) < 0:
            node.left = left(node.left, trace)
        return right(node, trace)
    if balance(node) < -1:
        if balance(node.right) > 0:
            node.right = right(node.right, trace)
        return left(node, trace)
    return node


def remove(node, key, trace):
    if node is None:
        return None
    if key < node.key:
        node.left = remove(node.left, key, trace)
    elif key > node.key:
        node.right = remove(node.right, key, trace)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        smallest = node.right
        while smallest.left is not None:
            smallest = smallest.left
        node.key = smallest.key
        node.right = remove(node.right, node.key, trace)
    return repair(node, trace)


def shape(node):
    if node is None:
        return "–"
    if node.left is None and node.right is None:
        return str(node.key)
    return f"{node.key}({shape(node.left)}, {shape(node.right)})"


if __name__ == "__main__":
    root = None
    for number in (5, 2, 8, 1, 3, 7, 10, 4, 6, 9, 11, 12):
        root = insert(root, number, [])
    print(height(root), shape(root))
    steps = []
    root = remove(root, 1, steps)
    print("".join(steps), height(root), shape(root))
    keys = []
    inorder(root, keys)
    print(*keys)
