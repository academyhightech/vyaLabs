class Node:
    __slots__ = ("record", "left", "right", "height")

    def __init__(self, record):
        self.record = record
        self.left = self.right = None
        self.height = 0


def height(node):
    return -1 if node is None else node.height


def update(node):
    node.height = 1 + max(height(node.left), height(node.right))
    return node


def rotate_right(node):
    top = node.left
    node.left, top.right = top.right, node
    update(node)
    return update(top)


def rotate_left(node):
    top = node.right
    node.right, top.left = top.left, node
    update(node)
    return update(top)


def insert(node, record, stats):
    if node is None:
        return Node(record)
    stats[0] += 1
    if record[0] < node.record[0]:
        node.left = insert(node.left, record, stats)
    else:
        node.right = insert(node.right, record, stats)
    balance = height(node.left) - height(node.right)
    if balance > 1:
        if height(node.left.left) < height(node.left.right):
            node.left = rotate_left(node.left)
        return rotate_right(node)
    if balance < -1:
        if height(node.right.right) < height(node.right.left):
            node.right = rotate_right(node.right)
        return rotate_left(node)
    return update(node)


def avl_sort(a):
    stats = [0, 0]
    root = None
    for record in a:
        root = insert(root, record, stats)
    stack, node, k = [], root, 0
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        a[k] = node.record
        stats[1] += 1
        k += 1
        node = node.right
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*avl_sort(records), *(f"{key}@{pos}" for key, pos in records))
