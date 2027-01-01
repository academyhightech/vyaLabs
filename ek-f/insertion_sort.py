def insertion_sort(a):
    comparisons = moves = 0
    for i in range(1, len(a)):
        item = a[i]
        j = i
        while j > 0:
            comparisons += 1
            if a[j - 1][0] <= item[0]:
                break
            a[j] = a[j - 1]
            moves += 1
            j -= 1
        a[j] = item
        moves += 1
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*insertion_sort(records), *(f"{key}@{pos}" for key, pos in records))
