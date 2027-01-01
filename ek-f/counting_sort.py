def counting_sort(a, k):
    accesses = moves = 0
    count = [0] * k
    for key, _ in a:
        if not 0 <= key < k:
            raise ValueError("key out of range")
        count[key] += 1
        accesses += 1
    total = 0
    for value in range(k):
        count[value], total = total, total + count[value]
        accesses += 1
    out = [None] * len(a)
    for record in a:
        out[count[record[0]]] = record
        count[record[0]] += 1
        accesses += 1
        moves += 1
    for i, record in enumerate(out):
        a[i] = record
        moves += 1
    return accesses, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*counting_sort(records, 100), *(f"{key}@{pos}" for key, pos in records))
