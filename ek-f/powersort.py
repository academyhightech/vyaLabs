from tim_sort import binary_insertion, count_run, merge_runs, min_run_length


def node_power(n, lo, first, second):
    a = 2 * lo + first
    b = a + first + second
    power = 0
    while True:
        power += 1
        if a >= n:
            a -= n
            b -= n
        elif b >= n:
            return power
        a <<= 1
        b <<= 1


def power_sort(a, min_merge=32):
    stats = [0, 0]
    n = len(a)
    min_run = min_run_length(n, min_merge)
    runs = []

    def merge_top():
        lo, first, _ = runs[-2]
        _, second, power = runs[-1]
        merge_runs(a, lo, lo + first, lo + first + second, stats)
        runs[-2:] = [(lo, first + second, power)]

    lo = 0
    while lo < n:
        length = count_run(a, lo, n, stats)
        if length < min_run:
            forced = min(n - lo, min_run)
            binary_insertion(a, lo, lo + forced, lo + length, stats)
            length = forced
        if runs:
            start, previous, _ = runs[-1]
            power = node_power(n, start, previous, length)
            while len(runs) > 1 and runs[-2][2] > power:
                merge_top()
            start, previous, _ = runs[-1]
            runs[-1] = (start, previous, power)
        runs.append((lo, length, 0))
        lo += length
    while len(runs) > 1:
        merge_top()
    return stats[0], stats[1]


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*power_sort(records, 2), *(f"{key}@{pos}" for key, pos in records))
