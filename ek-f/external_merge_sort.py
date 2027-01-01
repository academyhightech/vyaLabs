def make_runs(a, memory):
    runs, comparisons, writes = [], 0, 0
    for start in range(0, len(a), memory):
        chunk = a[start:start + memory]
        for i in range(1, len(chunk)):
            item = chunk[i]
            j = i
            while j > 0:
                comparisons += 1
                if chunk[j - 1][0] <= item[0]:
                    break
                chunk[j] = chunk[j - 1]
                j -= 1
            chunk[j] = item
        runs.append(chunk)
        writes += len(chunk)
    return runs, comparisons, writes


def merge_group(group):
    heads = [0] * len(group)
    out, comparisons = [], 0
    while True:
        best = -1
        for r, run in enumerate(group):
            if heads[r] == len(run):
                continue
            if best < 0:
                best = r
                continue
            comparisons += 1
            if run[heads[r]][0] < group[best][heads[best]][0]:
                best = r
        if best < 0:
            return out, comparisons
        out.append(group[best][heads[best]])
        heads[best] += 1


def merge_pass(runs, ways):
    merged, comparisons, writes = [], 0, 0
    for start in range(0, len(runs), ways):
        group = runs[start:start + ways]
        if len(group) == 1:
            merged.append(group[0])
            continue
        out, cost = merge_group(group)
        merged.append(out)
        comparisons += cost
        writes += len(out)
    return merged, comparisons, writes


def external_merge_sort(a, memory, ways):
    if memory < 1 or ways < 2:
        raise ValueError("memory >= 1 and ways >= 2 required")
    runs, comparisons, writes = make_runs(a, memory)
    while len(runs) > 1:
        runs, cost, written = merge_pass(runs, ways)
        comparisons += cost
        writes += written
    if runs:
        a[:] = runs[0]
    return comparisons, writes


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    stats = external_merge_sort(records, 3, 2)
    print(*stats, *(f"{key}@{pos}" for key, pos in records))
