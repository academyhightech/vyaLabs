class Node:
    __slots__ = ("record", "left", "right")

    def __init__(self, record):
        self.record = record
        self.left = self.right = None


def tree_sort(a):
    comparisons = moves = 0
    root = None
    for record in a:
        node = Node(record)
        if root is None:
            root = node
            continue
        parent = root
        while True:
            comparisons += 1
            if record[0] < parent.record[0]:
                if parent.left is None:
                    parent.left = node
                    break
                parent = parent.left
            else:
                if parent.right is None:
                    parent.right = node
                    break
                parent = parent.right
    stack, node, k = [], root, 0
    while stack or node is not None:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        a[k] = node.record
        moves += 1
        k += 1
        node = node.right
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*tree_sort(records), *(f"{key}@{pos}" for key, pos in records))
