class Node:
    def __init__(self, key):
        self.key = key
        self.child = [None, None]
        self.height = 0


def height(p):
    return p.height if p else -1


def update(p):
    p.height = 1 + max(map(height, p.child))


def rotate(p, side):
    q = p.child[side]
    p.child[side] = q.child[1 - side]
    q.child[1 - side] = p
    update(p)
    update(q)
    return q


def grow(m):
    k = 2 * m + 1
    while any(k % j == 0 for j in range(3, int(k**0.5) + 1, 2)):
        k += 2
    return k


class Lab:
    def __init__(self):
        self.data = []
        self.buckets = [[] for _ in range(1361)]
        self.root = None
        self.reset()

    def reset(self):
        self.array_cmp = self.hash_cmp = self.tree_cmp = 0
        self.shifts = self.moves = self.rotations = 0
        self.range_cmp = self.sort_cmp = self.sort_moves = 0
        self.found = False

    def lower(self, x):
        lo, hi = 0, len(self.data)
        while lo < hi:
            mid = lo + (hi - lo) // 2
            self.array_cmp += 1
            if self.data[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def bucket(self, x):
        return self.buckets[37 * x % len(self.buckets)]

    def visit(self, p, x, add):
        if not p:
            return Node(x) if add else None
        self.tree_cmp += 1
        if x == p.key:
            self.found = True
            return p
        side = int(x > p.key)
        p.child[side] = self.visit(p.child[side], x, add)
        if not add:
            return p
        update(p)
        q = p.child[side]
        if height(q) - height(p.child[1 - side]) > 1:
            if height(q.child[1 - side]) > height(q.child[side]):
                p.child[side] = rotate(q, 1 - side)
                self.rotations += 1
            self.rotations += 1
            return rotate(p, side)
        return p

    def step(self, x, add, expected):
        i = self.lower(x)
        if i < len(self.data):
            self.array_cmp += 1
        a = i < len(self.data) and self.data[i] == x
        b = False
        for y in self.bucket(x):
            self.hash_cmp += 1
            if y == x:
                b = True
                break
        self.found = False
        self.root = self.visit(self.root, x, add)
        if not (a == b == self.found == expected):
            raise ValueError(x)
        if add and not a:
            self.shifts += len(self.data) - i
            self.data.insert(i, x)
            if 4 * len(self.data) > 3 * len(self.buckets):
                old = self.buckets
                self.buckets = [[] for _ in range(grow(len(old)))]
                for row in old:
                    for y in row:
                        self.bucket(y).append(y)
                        self.moves += 1
            self.bucket(x).append(x)

    def collect(self, p, lo, hi, out):
        if p:
            self.range_cmp += 2
            left, right = p.key > lo, p.key < hi
            if left:
                self.collect(p.child[0], lo, hi, out)
            if p.key >= lo and p.key <= hi:
                out.append(p.key)
            if right:
                self.collect(p.child[1], lo, hi, out)

    def report(self, searches, lo, hi):
        for x in range(2, 2001, 2):
            self.step(x, True, False)
        self.reset()
        for i in range(searches):
            self.step(i + 1, False, i % 2 == 1)
        for i in range(100 - searches):
            self.step(1001 + 2 * i, True, False)

        work = [searches, self.array_cmp, self.shifts, self.hash_cmp,
                self.moves, self.tree_cmp, self.rotations]
        a, b, c = [], [], []
        self.array_cmp = 0
        i = self.lower(lo)
        while i < len(self.data):
            self.array_cmp += 1
            if self.data[i] > hi:
                break
            a.append(self.data[i])
            i += 1
        scanned = 0
        for row in self.buckets:
            for x in row:
                scanned += 1
                if lo <= x <= hi:
                    b.append(x)
        for i in range(1, len(b)):
            x, j = b[i], i
            while j > 0:
                self.sort_cmp += 1
                if b[j - 1] <= x:
                    break
                b[j] = b[j - 1]
                self.sort_moves += 1
                j -= 1
            b[j] = x
        self.collect(self.root, lo, hi, c)
        if not (a == b == c):
            raise ValueError("range")
        metrics = [self.array_cmp, len(self.buckets), scanned,
                   self.sort_cmp, self.sort_moves, self.range_cmp]
        return " ".join(map(str, work + metrics + a))


if __name__ == "__main__":
    for searches in (90, 10):
        print(Lab().report(searches, 990, 1020))
