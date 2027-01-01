def merge_sort(records):
    temp = [None] * len(records)
    calls = peak = 0

    def sort(lo, hi, depth):
        nonlocal calls, peak
        calls += 1
        peak = max(peak, depth)
        if hi - lo <= 1:
            return

        mid = lo + (hi - lo) // 2
        sort(lo, mid, depth + 1)
        sort(mid, hi, depth + 1)

        i, j = lo, mid
        for k in range(lo, hi):
            if j == hi or (i < mid and records[i][0] <= records[j][0]):
                temp[k] = records[i]
                i += 1
            else:
                temp[k] = records[j]
                j += 1
        for k in range(lo, hi):
            records[k] = temp[k]

    sort(0, len(records), 1)
    return calls, peak, len(temp)


if __name__ == "__main__":
    keys = [41, 12, 73, 30, 41, 18, 90, 5]
    catalog = [(key, pos) for pos, key in enumerate(keys)]
    print(*merge_sort(catalog))
    for key, pos in catalog:
        print(f"{key}@{pos}")
