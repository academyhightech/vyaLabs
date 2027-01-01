def cocktail_sort(a):
    comparisons = moves = 0
    lo, hi = 0, len(a) - 1
    while lo < hi:
        swapped = False
        for j in range(lo, hi):
            comparisons += 1
            if a[j][0] > a[j + 1][0]:
                a[j], a[j + 1] = a[j + 1], a[j]
                moves += 2
                swapped = True
        hi -= 1
        if not swapped:
            break
        swapped = False
        for j in range(hi, lo, -1):
            comparisons += 1
            if a[j - 1][0] > a[j][0]:
                a[j - 1], a[j] = a[j], a[j - 1]
                moves += 2
                swapped = True
        lo += 1
        if not swapped:
            break
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*cocktail_sort(records), *(f"{key}@{pos}" for key, pos in records))
