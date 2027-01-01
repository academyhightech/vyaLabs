import json
import platform
import random
import statistics
import sys
import time
from pathlib import Path

from bubble_sort import bubble_sort
from bucket_sort import bucket_sort
from counting_sort import counting_sort
from external_merge_sort import external_merge_sort
from heap_sort import heap_sort
from insertion_sort import insertion_sort
from intro_sort import intro_sort
from merge_sort import merge_sort
from quick_select import quick_select
from quick_sort import quick_sort
from radix_sort import radix_sort
from selection_sort import selection_sort
from shell_sort import ciura_gaps, shell_sort
from tim_sort import tim_sort
from tree_sort import tree_sort

SORTS = {
    "insertion": insertion_sort,
    "selection": selection_sort,
    "bubble": bubble_sort,
    "shell": lambda a: shell_sort(a, ciura_gaps(len(a))),
    "merge": merge_sort,
    "quick": lambda a: quick_sort(a, "hoare", "median3"),
    "quick3": lambda a: quick_sort(a, "three_way", "random"),
    "quick3m": lambda a: quick_sort(a, "three_way", "median3"),
    "heap": heap_sort,
    "tree": tree_sort,
    "counting": lambda a: counting_sort(a, len(a)),
    "radix": radix_sort,
    "bucket": lambda a: bucket_sort(a, len(a)),
    "tim": tim_sort,
    "intro": intro_sort,
    "select": lambda a: quick_select(a, len(a) // 2),
    "external": lambda a: external_merge_sort(a, 64, 4),
}
SMALL_ONLY = ("insertion", "selection", "bubble", "tree", "select")
INPUTS = ("random", "nearly", "reversed", "few", "equal")


def make_keys(kind, n, rng):
    if kind == "random":
        return rng.sample(range(n), n)
    if kind == "nearly":
        keys = list(range(n))
        for _ in range(n // 50):
            i = rng.randrange(n - 1)
            keys[i], keys[i + 1] = keys[i + 1], keys[i]
        return keys
    if kind == "reversed":
        return list(range(n - 1, -1, -1))
    if kind == "few":
        return [rng.randrange(8) * n // 8 for _ in range(n)]
    return [n // 2] * n


def benchmark(small=(250, 500, 1000, 2000), large=(4000, 8000, 16000, 32000),
              seeds=25, repeats=7):
    counters = {name: {kind: {} for kind in INPUTS} for name in SORTS}
    ns = {name: {kind: {} for kind in INPUTS} for name in SORTS}
    for kind in INPUTS:
        fixed = kind in ("reversed", "equal")
        for n in small + large:
            inputs = []
            for seed in range(1 if fixed else seeds):
                keys = make_keys(kind, n, random.Random(seed))
                inputs.append([(key, pos) for pos, key in enumerate(keys)])
            expected = [sorted(records) for records in inputs]
            for name, sort in SORTS.items():
                if n in large and name in SMALL_ONLY:
                    continue
                totals = [0, 0]
                for records, want in zip(inputs, expected):
                    work = records[:]
                    first, second = sort(work)
                    totals[0] += first
                    totals[1] += second
                    if name == "select":
                        assert work[n // 2][0] == want[n // 2][0]
                    else:
                        assert [key for key, _ in work] == [key for key, _ in want]
                counters[name][kind][str(n)] = [t / len(inputs) for t in totals]
                times = []
                for _ in range(repeats + 1):
                    work = inputs[0][:]
                    start = time.perf_counter_ns()
                    sort(work)
                    times.append(time.perf_counter_ns() - start)
                ns[name][kind][str(n)] = statistics.median(times[1:])
    return {
        "meta": {"python": platform.python_version(), "small": list(small),
                 "large": list(large), "seeds": seeds, "repeats": repeats},
        "counters": counters,
        "ns": ns,
    }


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    target = Path(__file__).with_name("sort_reference.json")
    target.write_text(json.dumps(benchmark(), indent=1) + "\n", encoding="utf-8")
    print("saved", target.name)
