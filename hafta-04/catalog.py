class Node:
    def __init__(self, key):
        self.key = key
        self.prev = self.next = None


class Catalog:
    def __init__(self):
        self.head = self.tail = None

    def append(self, key):
        node = Node(key)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        return node

    def unlink(self, node):
        left, right = node.prev, node.next
        if left is None:
            self.head = right
        else:
            left.next = right
        if right is None:
            self.tail = left
        else:
            right.prev = left
        node.prev = node.next = None
        return node

    def remove_first(self, key):
        node = self.head
        while node is not None:
            if node.key == key:
                return self.unlink(node)
            node = node.next
        return None


if __name__ == "__main__":
    catalog = Catalog()
    catalog.append(12)
    a = catalog.append(41)
    b = catalog.append(41)
    catalog.append(73)
    removed = catalog.unlink(b)
    print(int(removed is b), int(a.next is catalog.tail))
    removed = catalog.remove_first(41)
    print(int(removed is a), int(catalog.tail.prev is catalog.head))
