def shell_gaps(n):
    gaps = []
    gap = n // 2
    while gap > 0:
        gaps.append(gap)
        gap //= 2
    return gaps


def ciura_gaps(n):
    gaps = [1, 4, 10, 23, 57, 132, 301, 701]
    while gaps[-1] * 9 // 4 < n:
        gaps.append(gaps[-1] * 9 // 4)
    return [gap for gap in reversed(gaps) if gap < n or gap == 1]


def shell_sort(a, gaps):
    if any(gap < 1 for gap in gaps):
        raise ValueError("gaps must be positive")
    comparisons = moves = 0
    for gap in gaps:
        for i in range(gap, len(a)):
            item = a[i]
            j = i
            while j >= gap:
                comparisons += 1
                if a[j - gap][0] <= item[0]:
                    break
                a[j] = a[j - gap]
                moves += 1
                j -= gap
            a[j] = item
            moves += 1
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    stats = shell_sort(records, shell_gaps(len(records)))
    print(*stats, *(f"{key}@{pos}" for key, pos in records))
