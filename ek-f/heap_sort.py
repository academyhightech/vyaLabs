def sift_down(a, i, size, stats):
    item = a[i]
    while 2 * i + 1 < size:
        child = 2 * i + 1
        if child + 1 < size:
            stats[0] += 1
            if a[child + 1][0] > a[child][0]:
                child += 1
        stats[0] += 1
        if item[0] >= a[child][0]:
            break
        a[i] = a[child]
        stats[1] += 1
        i = child
    a[i] = item
    stats[1] += 1


def build_heap(a, stats):
    for i in range(len(a) // 2 - 1, -1, -1):
        sift_down(a, i, len(a), stats)


def heap_sort(a):
    stats = [0, 0]
    build_heap(a, stats)
    for end in range(len(a) - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        stats[1] += 2
        sift_down(a, 0, end, stats)
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*heap_sort(records), *(f"{key}@{pos}" for key, pos in records))
