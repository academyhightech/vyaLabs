"""Zincirli tabloyu yeni bir kova sayısına taşır. Düğümler yeniden kullanılır."""
from hash_catalog import Catalog


def grow(table, m):
    larger = Catalog(m)
    moves = []
    for node in table.heads:
        while node is not None:
            following = node.next
            i = larger.bucket(node.key)
            node.next = larger.heads[i]
            larger.heads[i] = node
            moves.append((node.key, i))
            node = following
    larger.size = table.size
    return larger, moves


def chains(table):
    rows = []
    for node in table.heads:
        keys = []
        while node is not None:
            keys.append(node.key)
            node = node.next
        rows.append(keys)
    return rows


if __name__ == "__main__":
    for size in (10, 11):
        catalog = Catalog(5)
        for number in (1, 6, 11, 2):
            catalog.add(number)
        print("5:", {i: keys for i, keys in enumerate(chains(catalog)) if keys})
        catalog, moved = grow(catalog, size)
        print(f"{size}:", {i: keys for i, keys in enumerate(chains(catalog)) if keys})
        print("taşıma:", *moved)
