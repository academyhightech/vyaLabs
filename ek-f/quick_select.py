def median_to_end(a, lo, hi, stats):
    i, j, k = lo, lo + (hi - lo) // 2, hi - 1
    stats[0] += 1
    if a[j][0] < a[i][0]:
        i, j = j, i
    stats[0] += 1
    if a[k][0] < a[j][0]:
        j, k = k, j
        stats[0] += 1
        if a[j][0] < a[i][0]:
            i, j = j, i
    if j != hi - 1:
        a[hi - 1], a[j] = a[j], a[hi - 1]
        stats[1] += 2


def partition(a, lo, hi, stats):
    pivot = a[hi - 1][0]
    p = lo
    for j in range(lo, hi - 1):
        stats[0] += 1
        if a[j][0] <= pivot:
            a[p], a[j] = a[j], a[p]
            stats[1] += 2
            p += 1
    a[p], a[hi - 1] = a[hi - 1], a[p]
    stats[1] += 2
    return p


def quick_select(a, k):
    if not 0 <= k < len(a):
        raise ValueError("rank out of range")
    stats = [0, 0]
    lo, hi = 0, len(a)
    while hi - lo > 1:
        median_to_end(a, lo, hi, stats)
        p = partition(a, lo, hi, stats)
        if k == p:
            break
        if k < p:
            hi = p
        else:
            lo = p + 1
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    stats = quick_select(records, 3)
    print(*stats, *(f"{key}@{pos}" for key, pos in records))
