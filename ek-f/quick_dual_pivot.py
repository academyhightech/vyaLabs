def dual_pivot_quick_sort(a):
    stats = [0, 0]

    def swap(i, j):
        a[i], a[j] = a[j], a[i]
        stats[1] += 2

    def partition(lo, hi):
        stats[0] += 1
        if a[lo][0] > a[hi - 1][0]:
            swap(lo, hi - 1)
        small, large = a[lo][0], a[hi - 1][0]
        lt, i, gt = lo + 1, lo + 1, hi - 2
        while i <= gt:
            key = a[i][0]
            stats[0] += 1
            if key < small:
                swap(i, lt)
                lt += 1
                i += 1
                continue
            stats[0] += 1
            if key > large:
                swap(i, gt)
                gt -= 1
            else:
                i += 1
        lt -= 1
        gt += 1
        swap(lo, lt)
        swap(hi - 1, gt)
        return lt, gt

    def sort(lo, hi):
        while hi - lo > 1:
            lt, gt = partition(lo, hi)
            parts = sorted(((lo, lt), (lt + 1, gt), (gt + 1, hi)),
                           key=lambda part: part[1] - part[0])
            sort(*parts[0])
            sort(*parts[1])
            lo, hi = parts[2]

    sort(0, len(a))
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*dual_pivot_quick_sort(records), *(f"{key}@{pos}" for key, pos in records))
