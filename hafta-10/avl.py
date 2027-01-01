class Node:
    def __init__(self, key):
        self.key = key
        self.left = self.right = None
        self.height = 0


def height(node):
    return -1 if node is None else node.height


def update(node):
    node.height = 1 + max(height(node.left), height(node.right))


def balance(node):
    return height(node.left) - height(node.right)


def right(x, trace):
    y = x.left
    x.left = y.right
    y.right = x
    update(x)
    update(y)
    trace.append("R")
    return y


def left(x, trace):
    y = x.right
    x.right = y.left
    y.left = x
    update(x)
    update(y)
    trace.append("L")
    return y


def insert(node, key, trace):
    if node is None:
        return Node(key)
    if key < node.key:
        node.left = insert(node.left, key, trace)
    elif key > node.key:
        node.right = insert(node.right, key, trace)
    else:
        return node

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


def inorder(node, out):
    if node is not None:
        inorder(node.left, out)
        out.append(node.key)
        inorder(node.right, out)


if __name__ == "__main__":
    for keys in ((30, 20, 10), (30, 10, 20), (10, 20, 30), (10, 30, 20)):
        root = None
        trace, out = [], []
        for key in keys:
            root = insert(root, key, trace)
        inorder(root, out)
        print("".join(trace), root.key, height(root), balance(root), out)
