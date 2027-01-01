def min_run_length(n, min_merge):
    if min_merge < 2:
        raise ValueError("min_merge >= 2 required")
    extra = 0
    while n >= min_merge:
        extra |= n & 1
        n >>= 1
    return n + extra


def count_run(a, lo, hi, stats):
    end = lo + 1
    if end == hi:
        return 1
    stats[0] += 1
    if a[end][0] < a[lo][0]:
        end += 1
        while end < hi:
            stats[0] += 1
            if a[end][0] >= a[end - 1][0]:
                break
            end += 1
        i, j = lo, end - 1
        while i < j:
            a[i], a[j] = a[j], a[i]
            stats[1] += 2
            i += 1
            j -= 1
    else:
        end += 1
        while end < hi:
            stats[0] += 1
            if a[end][0] < a[end - 1][0]:
                break
            end += 1
    return end - lo


def binary_insertion(a, lo, hi, start, stats):
    for i in range(start, hi):
        item = a[i]
        left, right = lo, i
        while left < right:
            mid = (left + right) // 2
            stats[0] += 1
            if a[mid][0] <= item[0]:
                left = mid + 1
            else:
                right = mid
        for j in range(i, left, -1):
            a[j] = a[j - 1]
            stats[1] += 1
        a[left] = item
        stats[1] += 1


def merge_runs(a, lo, mid, hi, stats):
    left = a[lo:mid]
    stats[1] += mid - lo
    i, j, k = 0, mid, lo
    while i < len(left) and j < hi:
        stats[0] += 1
        if a[j][0] < left[i][0]:
            a[k] = a[j]
            j += 1
        else:
            a[k] = left[i]
            i += 1
        k += 1
        stats[1] += 1
    while i < len(left):
        a[k] = left[i]
        i += 1
        k += 1
        stats[1] += 1


def merge_at(a, runs, n, stats):
    lo, first = runs[n]
    second = runs[n + 1][1]
    merge_runs(a, lo, lo + first, lo + first + second, stats)
    runs[n] = (lo, first + second)
    del runs[n + 1]


def merge_collapse(a, runs, stats):
    while len(runs) > 1:
        n = len(runs) - 2
        if (n > 0 and runs[n - 1][1] <= runs[n][1] + runs[n + 1][1]) or (
                n > 1 and runs[n - 2][1] <= runs[n - 1][1] + runs[n][1]):
            if runs[n - 1][1] < runs[n + 1][1]:
                n -= 1
        elif runs[n][1] > runs[n + 1][1]:
            break
        merge_at(a, runs, n, stats)


def tim_sort(a, min_merge=32):
    stats = [0, 0]
    n = len(a)
    min_run = min_run_length(n, min_merge)
    runs = []
    lo = 0
    while lo < n:
        length = count_run(a, lo, n, stats)
        if length < min_run:
            forced = min(n - lo, min_run)
            binary_insertion(a, lo, lo + forced, lo + length, stats)
            length = forced
        runs.append((lo, length))
        merge_collapse(a, runs, stats)
        lo += length
    while len(runs) > 1:
        n = len(runs) - 2
        if n > 0 and runs[n - 1][1] < runs[n + 1][1]:
            n -= 1
        merge_at(a, runs, n, stats)
    return stats[0], stats[1]


if __name__ == "__main__":
    keys = [41, 12, 73, 30, 41, 18, 90, 5]
    for min_merge in (32, 2):
        records = [(key, pos) for pos, key in enumerate(keys)]
        stats = tim_sort(records, min_merge)
        print(*stats, *(f"{key}@{pos}" for key, pos in records))
