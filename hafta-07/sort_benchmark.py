import random
import statistics
import time


def insertion(a):
    count = shifts = 0
    for i in range(1, len(a)):
        item = a[i]
        j = i
        while j > 0:
            count += 1
            if a[j - 1][0] <= item[0]:
                break
            a[j] = a[j - 1]
            j -= 1
            shifts += 1
        a[j] = item
    return count, shifts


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


def quick(a, seed):
    rng = random.Random(seed)
    stack = [(0, len(a))]
    count = 0
    while stack:
        lo, hi = stack.pop()
        if hi - lo < 2:
            continue
        j = rng.randrange(lo, hi)
        a[j], a[hi-1] = a[hi-1], a[j]
        p = lo
        for i in range(lo, hi-1):
            count += 1
            if a[i][0] <= a[hi-1][0]:
                a[i], a[p] = a[p], a[i]
                p += 1
        a[p], a[hi-1] = a[hi-1], a[p]
        stack.extend([(lo, p), (p+1, hi)])
    return count


def benchmark(sizes=(64, 128, 256, 512), repeats=7, seeds=25):
    for n in sizes:
        for mode in ('rastgele', 'yakın', 'ters', 'tekrarlı'):
            for seed in range(seeds if mode != 'ters' else 1):
                rng = random.Random(seed)
                keys = list(range(n))
                if mode == 'rastgele':
                    rng.shuffle(keys)
                elif mode == 'yakın':
                    for _ in range(max(1, n//50)):
                        i = rng.randrange(n-1)
                        keys[i], keys[i+1] = keys[i+1], keys[i]
                elif mode == 'ters':
                    keys.reverse()
                else:
                    keys = [rng.randrange(8) for _ in keys]
                base = list(zip(keys, range(n)))
                for name, fn in [('Ekleme', insertion),
                                 ('Birleştirme', merge_sort),
                                 ('Hızlı', lambda a: quick(a, 7000+seed))]:
                    a = base.copy()
                    cost = fn(a)
                    assert sorted(a) == sorted(base)
                    assert [x for x, _ in a] == sorted(keys)
                    if name != 'Hızlı':
                        assert a == sorted(base)
                    cmp, shifts = cost if name == 'Ekleme' else (cost, None)
                    times = []
                    batch = 1
                    # Time the same input separately from seed variation.
                    if seed == 0:
                        target = 10_000_000
                        while len(times) < repeats:
                            copies = [base.copy() for _ in range(batch)]
                            start = time.perf_counter_ns()
                            for a in copies:
                                fn(a)
                            dt = time.perf_counter_ns() - start
                            if dt < target:
                                times.clear()
                                batch *= 2
                                continue
                            times.append(dt / batch)
                            if len(times) == repeats and target < 100_000_000:
                                q = statistics.quantiles(times, method='inclusive')
                                if q[2] - q[0] > q[1] / 4:
                                    target = min(2 * target, 100_000_000)
                                    times.clear()
                    row = dict(n=n, mode=mode, seed=seed, method=name,
                               cmp=cmp, shifts=shifts, ns=times, batch=batch)
                    if times:
                        q = statistics.quantiles(times, method='inclusive')
                        row.update(median=q[1], iqr=q[2]-q[0],
                                   low=min(times), high=max(times))
                    yield row


if __name__ == '__main__':
    import gc
    import json
    import platform
    import sys
    from pathlib import Path
    data = dict(os=platform.platform(), python=sys.version,
                cpu=platform.processor(), gc=gc.isenabled(),
                rows=list(benchmark()))
    Path(__file__).with_name('sorting.json').write_text(
        json.dumps(data, indent=2), encoding='utf8')
