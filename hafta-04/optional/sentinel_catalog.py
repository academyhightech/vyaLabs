"""Seçmeli: uçları tek bir bekçi düğümde birleşen çift bağlı liste."""


class Node:
    def __init__(self, key):
        self.key = key
        self.prev = self.next = self


class SentinelCatalog:
    def __init__(self):
        self.guard = Node(None)

    def append(self, key):
        node = Node(key)
        last = self.guard.prev
        node.prev = last
        node.next = self.guard
        last.next = node
        self.guard.prev = node
        return node

    def unlink(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = node.next = node
        return node

    def forward(self):
        nodes, node = [], self.guard.next
        while node is not self.guard:
            nodes.append(node)
            node = node.next
        return nodes

    def backward(self):
        nodes, node = [], self.guard.prev
        while node is not self.guard:
            nodes.append(node)
            node = node.prev
        return nodes


if __name__ == "__main__":
    catalog = SentinelCatalog()
    first, *_, last = [catalog.append(key) for key in (12, 41, 73)]
    catalog.unlink(first)
    catalog.unlink(last)
    print(*(node.key for node in catalog.forward()))
