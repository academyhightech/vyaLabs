def choose_pivot(a, lo, hi, rule, stats):
    if rule == "last":
        return hi - 1
    if rule == "random":
        x = stats[2]
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        stats[2] = x
        return lo + x % (hi - lo)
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
    return j


def partition_lomuto(a, lo, hi, stats):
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
    return p, p + 1


def partition_hoare(a, lo, hi, stats):
    pivot = a[lo][0]
    i, j = lo - 1, hi
    while True:
        i += 1
        stats[0] += 1
        while a[i][0] < pivot:
            i += 1
            stats[0] += 1
        j -= 1
        stats[0] += 1
        while a[j][0] > pivot:
            j -= 1
            stats[0] += 1
        if i >= j:
            return j + 1, j + 1
        a[i], a[j] = a[j], a[i]
        stats[1] += 2


def partition_three_way(a, lo, hi, stats):
    pivot = a[lo][0]
    lt, i, gt = lo, lo + 1, hi
    while i < gt:
        key = a[i][0]
        stats[0] += 1
        if key < pivot:
            a[lt], a[i] = a[i], a[lt]
            stats[1] += 2
            lt += 1
            i += 1
            continue
        stats[0] += 1
        if key > pivot:
            gt -= 1
            a[i], a[gt] = a[gt], a[i]
            stats[1] += 2
        else:
            i += 1
    return lt, gt


PARTITIONS = {"lomuto": partition_lomuto, "hoare": partition_hoare,
              "three_way": partition_three_way}


def quick_sort(a, scheme="lomuto", rule="last", seed=1):
    stats = [0, 0, seed]
    partition = PARTITIONS[scheme]

    def sort(lo, hi):
        while hi - lo > 1:
            chosen = choose_pivot(a, lo, hi, rule, stats)
            home = hi - 1 if scheme == "lomuto" else lo
            if chosen != home:
                a[chosen], a[home] = a[home], a[chosen]
                stats[1] += 2
            left_end, right_start = partition(a, lo, hi, stats)
            if left_end - lo < hi - right_start:
                sort(lo, left_end)
                lo = right_start
            else:
                sort(right_start, hi)
                hi = left_end

    sort(0, len(a))
    return stats[0], stats[1]


if __name__ == "__main__":
    keys = [41, 12, 73, 30, 41, 18, 90, 5]
    for scheme, rule in (("lomuto", "last"), ("hoare", "median3"), ("three_way", "median3")):
        records = [(key, pos) for pos, key in enumerate(keys)]
        stats = quick_sort(records, scheme, rule)
        print(*stats, *(f"{key}@{pos}" for key, pos in records))
