def merge(a, temp, lo, mid, hi):
    comparisons = 0
    i, j = lo, mid
    for k in range(lo, hi):
        if i < mid and j < hi:
            comparisons += 1
        if j == hi or (i < mid and a[i][0] <= a[j][0]):
            temp[k] = a[i]
            i += 1
        else:
            temp[k] = a[j]
            j += 1
    for k in range(lo, hi):
        a[k] = temp[k]
    return comparisons, 2 * (hi - lo)


def merge_sort(a):
    temp = [None] * len(a)

    def sort(lo, hi):
        if hi - lo < 2:
            return 0, 0
        mid = lo + (hi - lo) // 2
        left, right = sort(lo, mid), sort(mid, hi)
        last = merge(a, temp, lo, mid, hi)
        return left[0] + right[0] + last[0], left[1] + right[1] + last[1]

    return sort(0, len(a))


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*merge_sort(records), *(f"{key}@{pos}" for key, pos in records))
