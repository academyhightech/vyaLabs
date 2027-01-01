def bubble_sort(a):
    comparisons = moves = 0
    last = len(a) - 1
    while last > 0:
        swapped = False
        for j in range(last):
            comparisons += 1
            if a[j][0] > a[j + 1][0]:
                a[j], a[j + 1] = a[j + 1], a[j]
                moves += 2
                swapped = True
        if not swapped:
            break
        last -= 1
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*bubble_sort(records), *(f"{key}@{pos}" for key, pos in records))
