def radix_sort(a, base=10):
    if base < 2:
        raise ValueError("base >= 2 required")
    accesses = moves = 0
    largest = 0
    for key, _ in a:
        if key < 0:
            raise ValueError("negative key")
        largest = max(largest, key)
    out = [None] * len(a)
    exp = 1
    while largest // exp > 0:
        count = [0] * base
        for key, _ in a:
            count[key // exp % base] += 1
            accesses += 1
        total = 0
        for digit in range(base):
            count[digit], total = total, total + count[digit]
            accesses += 1
        for record in a:
            digit = record[0] // exp % base
            out[count[digit]] = record
            count[digit] += 1
            accesses += 1
            moves += 1
        for i, record in enumerate(out):
            a[i] = record
            moves += 1
        exp *= base
    return accesses, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*radix_sort(records), *(f"{key}@{pos}" for key, pos in records))
