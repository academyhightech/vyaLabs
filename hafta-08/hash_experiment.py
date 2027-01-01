"""Sayaç ve süre deneyini çalıştırır, ham verileri data/ klasörüne yazar."""
import csv
import gc
import json
import os
import platform
import sys
import time
from datetime import date
from pathlib import Path

from hash_expected_cost import build, trial

DATA = Path(__file__).resolve().parents[1] / "data"
M, SIZES, STEPS = 100, (50, 100, 200), (1, 5)
TRIALS, TIMED, REPEATS = 200, 25, 7
WINDOW_NS = 10_000_000


def seed(n, t):
    return 10_000 * n + t


def count_rows():
    for step in STEPS:
        for n in SIZES:
            for t in range(TRIALS):
                table, _, _ = build(M, n, step, seed(n, t))
                lengths = []
                for node in table.heads:
                    length = 0
                    while node is not None:
                        length += 1
                        node = node.next
                    lengths.append(length)
                yield (step, n, seed(n, t), *trial(M, n, step, seed(n, t)),
                       sum(length > 0 for length in lengths), max(lengths))


def window(table, queries, rounds):
    find = table.find
    start = time.perf_counter_ns()
    for _ in range(rounds):
        for key in queries:
            find(key)
    return time.perf_counter_ns() - start


def measure(table, queries):
    """Yedi pencerenin hepsi en az 10 ms sürene kadar tur sayısını artırır."""
    rounds = 1
    while (elapsed := window(table, queries, rounds)) < WINDOW_NS:
        rounds = max(rounds + 1, int(rounds * 1.3 * WINDOW_NS / elapsed))
    restarts = 0
    while True:
        windows = [window(table, queries, rounds) for _ in range(REPEATS)]
        if min(windows) >= WINDOW_NS:
            return rounds, restarts, windows
        rounds = int(rounds * 1.3) + 1
        restarts += 1


def time_rows():
    enabled = gc.isenabled()
    gc.disable()
    try:
        for t in range(TIMED):
            for n in SIZES:
                for step in STEPS:
                    table, stored, absent = build(M, n, step, seed(n, t))
                    for kind, queries in (("hit", stored), ("miss", absent)):
                        rounds, restarts, windows = measure(table, queries)
                        for repeat, elapsed in enumerate(windows):
                            yield (step, n, seed(n, t), kind, repeat, rounds,
                                   len(queries), elapsed, restarts)
    finally:
        if enabled:
            gc.enable()


def write(name, header, rows):
    with open(DATA / name, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def main():
    write("hash_counts.csv", ("step", "n", "seed", "hit_total", "miss_total",
                              "used_buckets", "longest_chain"), count_rows())
    write("hash_times.csv", ("step", "n", "seed", "kind", "repeat", "rounds",
                             "queries", "window_ns", "restarts"), list(time_rows()))
    environment = {
        "date": date.today().isoformat(),
        "python": sys.version,
        "implementation": platform.python_implementation(),
        "system": platform.platform(),
        "processor": platform.processor(),
        "logical_cpus": os.cpu_count(),
        "clock_resolution_ns": time.get_clock_info("perf_counter").resolution * 1e9,
        "gc_during_timing": "kapalı, sonra önceki durumuna getirildi",
        "window_target_ns": WINDOW_NS,
        "repeats": REPEATS,
        "background_load": " ".join(sys.argv[1:]) or "kaydedilmedi",
    }
    (DATA / "environment.json").write_text(
        json.dumps(environment, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
