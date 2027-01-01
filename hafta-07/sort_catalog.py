def insertion(a):
    count = 0
    for i in range(1, len(a)):
        item = a[i]
        j = i
        while j > 0:
            count += 1
            if a[j - 1][0] <= item[0]:
                break
            a[j] = a[j - 1]
            j -= 1
        a[j] = item
    return count


def merge_sort(a):
    temp = [None] * len(a)

    def visit(lo, hi):
        if hi - lo < 2:
            return 0
        mid = lo + (hi - lo) // 2
        count = visit(lo, mid) + visit(mid, hi)
        i, j = lo, mid
        for k in range(lo, hi):
            if i < mid and j < hi:
                count += 1
            if j == hi or (i < mid and a[i][0] <= a[j][0]):
                temp[k] = a[i]
                i += 1
            else:
                temp[k] = a[j]
                j += 1
        for k in range(lo, hi):
            a[k] = temp[k]
        return count

    return visit(0, len(a))


def quick_sort(a, lo, hi):
    if hi - lo < 2:
        return 0
    pivot = a[hi - 1][0]
    p = lo
    for j in range(lo, hi - 1):
        if a[j][0] <= pivot:
            a[p], a[j] = a[j], a[p]
            p += 1
    a[p], a[hi - 1] = a[hi - 1], a[p]
    left = quick_sort(a, lo, p)
    right = quick_sort(a, p + 1, hi)
    return hi - lo - 1 + left + right


if __name__ == "__main__":
    keys = [2, 2, 1]
    for sort in (insertion, merge_sort, quick_sort):
        records = [(key, i) for i, key in enumerate(keys)]
        count = sort(records, 0, len(records)) if sort is quick_sort else sort(records)
        print(count, *(f"{key}@{pos}" for key, pos in records))
