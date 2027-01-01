import heapq
import tempfile
from pathlib import Path


def external_file_sort(source, target, memory):
    if memory < 1:
        raise ValueError("memory >= 1 required")
    with tempfile.TemporaryDirectory() as folder:
        paths = []
        with open(source, encoding="ascii") as lines:
            while True:
                chunk = [int(line) for _, line in zip(range(memory), lines)]
                if not chunk:
                    break
                chunk.sort()
                path = Path(folder, f"run{len(paths)}.txt")
                path.write_text("".join(f"{key}\n" for key in chunk), encoding="ascii")
                paths.append(path)
        files = [open(path, encoding="ascii") for path in paths]
        try:
            with open(target, "w", encoding="ascii", newline="\n") as out:
                for key in heapq.merge(*(map(int, f) for f in files)):
                    out.write(f"{key}\n")
        finally:
            for f in files:
                f.close()
    return len(paths)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        source, target = Path(folder, "in.txt"), Path(folder, "out.txt")
        source.write_text("41\n12\n73\n30\n41\n18\n90\n5\n", encoding="ascii")
        runs = external_file_sort(source, target, 3)
        print(runs, *target.read_text(encoding="ascii").split())
