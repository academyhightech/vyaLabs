def insertion_range(a, lo, hi, stats):
    for i in range(lo + 1, hi):
        item = a[i]
        j = i
        while j > lo:
            stats[0] += 1
            if a[j - 1][0] <= item[0]:
                break
            a[j] = a[j - 1]
            stats[1] += 1
            j -= 1
        a[j] = item
        stats[1] += 1


def sift_down(a, lo, i, size, stats):
    item = a[lo + i]
    while 2 * i + 1 < size:
        child = 2 * i + 1
        if child + 1 < size:
            stats[0] += 1
            if a[lo + child + 1][0] > a[lo + child][0]:
                child += 1
        stats[0] += 1
        if item[0] >= a[lo + child][0]:
            break
        a[lo + i] = a[lo + child]
        stats[1] += 1
        i = child
    a[lo + i] = item
    stats[1] += 1


def heap_range(a, lo, hi, stats):
    size = hi - lo
    for i in range(size // 2 - 1, -1, -1):
        sift_down(a, lo, i, size, stats)
    for end in range(size - 1, 0, -1):
        a[lo], a[lo + end] = a[lo + end], a[lo]
        stats[1] += 2
        sift_down(a, lo, 0, end, stats)


def median_to_front(a, lo, hi, stats):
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
    if j != lo:
        a[lo], a[j] = a[j], a[lo]
        stats[1] += 2


def partition(a, lo, hi, stats):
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
            return j + 1
        a[i], a[j] = a[j], a[i]
        stats[1] += 2


def intro_sort(a, depth_limit=None, small=16):
    if small < 1:
        raise ValueError("small >= 1 required")
    stats = [0, 0]
    if depth_limit is None:
        depth_limit = 2 * (len(a).bit_length() - 1) if a else 0

    def sort(lo, hi, depth):
        while hi - lo > small:
            if depth == 0:
                heap_range(a, lo, hi, stats)
                return
            depth -= 1
            median_to_front(a, lo, hi, stats)
            cut = partition(a, lo, hi, stats)
            sort(cut, hi, depth)
            hi = cut
        insertion_range(a, lo, hi, stats)

    sort(0, len(a), depth_limit)
    return stats[0], stats[1]


if __name__ == "__main__":
    keys = [41, 12, 73, 30, 41, 18, 90, 5]
    for depth_limit, small in ((None, 16), (1, 3)):
        records = [(key, pos) for pos, key in enumerate(keys)]
        stats = intro_sort(records, depth_limit, small)
        print(*stats, *(f"{key}@{pos}" for key, pos in records))
