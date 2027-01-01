def radix_sort_msd(a, base=10):
    if base < 2:
        raise ValueError("base >= 2 required")
    stats = [0, 0]
    largest = 0
    for key, _ in a:
        if key < 0:
            raise ValueError("negative key")
        largest = max(largest, key)
    top = 1
    while largest // top >= base:
        top *= base
    out = [None] * len(a)

    def sort(lo, hi, exp):
        if hi - lo < 2 or exp == 0:
            return
        count = [0] * (base + 1)
        for i in range(lo, hi):
            count[a[i][0] // exp % base + 1] += 1
            stats[0] += 1
        for digit in range(base):
            count[digit + 1] += count[digit]
            stats[0] += 1
        starts = count[:]
        for i in range(lo, hi):
            digit = a[i][0] // exp % base
            out[lo + count[digit]] = a[i]
            count[digit] += 1
            stats[0] += 1
            stats[1] += 1
        for i in range(lo, hi):
            a[i] = out[i]
            stats[1] += 1
        for digit in range(base):
            sort(lo + starts[digit], lo + starts[digit + 1], exp // base)

    sort(0, len(a), top)
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*radix_sort_msd(records), *(f"{key}@{pos}" for key, pos in records))
