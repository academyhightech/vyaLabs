class Node:
    def __init__(self, key, next_node):
        self.key = key
        self.next = next_node


class Catalog:
    def __init__(self, m):
        if m <= 0:
            raise ValueError("capacity")
        self.heads = [None] * m
        self.size = 0

    def bucket(self, key):
        if not 1 <= key <= 2_147_483_647:
            raise ValueError("key")
        return key % len(self.heads)

    def find(self, key):
        node = self.heads[self.bucket(key)]
        count = 0
        while node is not None:
            count += 1
            if node.key == key:
                return True, count
            node = node.next
        return False, count

    def add(self, key):
        if self.find(key)[0]:
            return False
        i = self.bucket(key)
        self.heads[i] = Node(key, self.heads[i])
        self.size += 1
        return True

    def remove(self, key):
        i = self.bucket(key)
        prev = None
        node = self.heads[i]
        while node is not None:
            if node.key == key:
                if prev is None:
                    self.heads[i] = node.next
                else:
                    prev.next = node.next
                self.size -= 1
                return True
            prev = node
            node = node.next
        return False


if __name__ == "__main__":
    catalog = Catalog(5)
    catalog.add(1)
    catalog.add(6)
    catalog.remove(6)
    for key in (1, 6):
        found, count = catalog.find(key)
        print(key, int(found), count)

    for step in (1, 5):
        for n in (1, 5, 10):
            table = Catalog(5)
            for i in range(n):
                table.add(1 + step * i)
            hits = sum(table.find(1 + step * i)[1] for i in range(n))
            misses = sum(table.find(k)[1] for k in range(51, 56))
            print(step, table.size, hits, misses, table.find(51)[1])
