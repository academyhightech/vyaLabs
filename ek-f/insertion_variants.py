def binary_insertion_sort(a):
    comparisons = moves = 0
    for i in range(1, len(a)):
        item = a[i]
        lo, hi = 0, i
        while lo < hi:
            mid = (lo + hi) // 2
            comparisons += 1
            if a[mid][0] <= item[0]:
                lo = mid + 1
            else:
                hi = mid
        for j in range(i, lo, -1):
            a[j] = a[j - 1]
            moves += 1
        a[lo] = item
        moves += 1
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*binary_insertion_sort(records), *(f"{key}@{pos}" for key, pos in records))
