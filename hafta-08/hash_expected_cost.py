import math
import random
import statistics


class Node:
    def __init__(self, key, next_node):
        self.key = key
        self.next = next_node


class Catalog:
    def __init__(self, m):
        self.heads = [None] * m

    def find(self, key):
        node = self.heads[key % len(self.heads)]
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
        i = key % len(self.heads)
        self.heads[i] = Node(key, self.heads[i])
        return True


def build(m, n, step, seed):
    rng = random.Random(seed)
    keys = [step * k for k in rng.sample(range(1, 200_001), n + m)]
    table = Catalog(m)
    for key in keys[:n]:
        table.add(key)
    return table, keys[:n], keys[n:]


def trial(m, n, step, seed):
    table, stored, absent = build(m, n, step, seed)
    hits = sum(table.find(key)[1] for key in stored)
    misses = sum(table.find(key)[1] for key in absent)
    return hits, misses


def report(m=100, sizes=(50, 100, 200), trials=200):
    for step in (1, 5):
        reachable = m // math.gcd(step, m)
        for n in sizes:
            rows = [trial(m, n, step, 10_000 * n + t) for t in range(trials)]
            hit = [row[0] / n for row in rows]
            miss = [row[1] / m for row in rows]
            for name, sample, theory in (
                ("başarılı", hit, 1 + (n - 1) / (2 * reachable)),
                ("başarısız", miss, n / reachable),
            ):
                mean = statistics.mean(sample)
                deviation = statistics.stdev(sample)
                error = deviation / math.sqrt(trials)
                print(f"{step} {n} {name} {mean:.3f} {deviation:.3f} "
                      f"{error:.3f} {theory:.3f}")


if __name__ == "__main__":
    report()
