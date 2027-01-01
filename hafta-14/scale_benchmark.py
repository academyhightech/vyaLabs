class SortedArrayCatalog:
    def __init__(self):
        self.data = []
        self.cmp = 0
        self.shifts = 0
        self.range_cmp = 0

    def lower(self, x):
        lo, hi = 0, len(self.data)
        while lo < hi:
            mid = lo + (hi - lo) // 2
            self.cmp += 1
            if self.data[mid] < x:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def search(self, x):
        i = self.lower(x)
        if i < len(self.data):
            self.cmp += 1
        return i < len(self.data) and self.data[i] == x

    def insert(self, x):
        i = self.lower(x)
        if i < len(self.data):
            self.cmp += 1
        if not (i < len(self.data) and self.data[i] == x):
            self.shifts += len(self.data) - i
            self.data.insert(i, x)

    def range_query(self, lo, hi):
        out = []
        saved = self.cmp
        i = self.lower(lo)
        self.range_cmp = self.cmp - saved
        self.cmp = saved
        while i < len(self.data):
            self.range_cmp += 1
            if self.data[i] > hi:
                break
            out.append(self.data[i])
            i += 1
        return out


def grow(m):
    k = 2 * m + 1
    while any(k % j == 0 for j in range(3, int(k**0.5) + 1, 2)):
        k += 2
    return k


class HashCatalog:
    def __init__(self, m):
        self.buckets = [[] for _ in range(m)]
        self.size = 0
        self.cmp = 0
        self.moves = 0
        self.scanned = 0
        self.sort_cmp = 0
        self.sort_moves = 0

    def bucket(self, x):
        return self.buckets[37 * x % len(self.buckets)]

    def search(self, x):
        for y in self.bucket(x):
            self.cmp += 1
            if y == x:
                return True
        return False

    def insert(self, x):
        if self.search(x):
            return
        self.size += 1
        if 4 * self.size > 3 * len(self.buckets):
            old = self.buckets
            self.buckets = [[] for _ in range(grow(len(old)))]
            for row in old:
                for y in row:
                    self.bucket(y).append(y)
                    self.moves += 1
        self.bucket(x).append(x)

    def range_query(self, lo, hi):
        out = []
        self.scanned = self.sort_cmp = self.sort_moves = 0
        for row in self.buckets:
            for x in row:
                self.scanned += 1
                if lo <= x <= hi:
                    out.append(x)
        for i in range(1, len(out)):
            x, j = out[i], i
            while j > 0:
                self.sort_cmp += 1
                if out[j - 1] <= x:
                    break
                out[j] = out[j - 1]
                self.sort_moves += 1
                j -= 1
            out[j] = x
        return out


class Node:
    def __init__(self, key):
        self.key = key
        self.child = [None, None]
        self.height = 0


def height(p):
    return p.height if p else -1


def update(p):
    p.height = 1 + max(height(p.child[0]), height(p.child[1]))


def rotate(p, side):
    q = p.child[side]
    p.child[side] = q.child[1 - side]
    q.child[1 - side] = p
    update(p)
    update(q)
    return q


class AvlCatalog:
    def __init__(self):
        self.root = None
        self.cmp = 0
        self.rotations = 0
        self.range_cmp = 0
        self.found = False

    def visit(self, p, x, add):
        if not p:
            return Node(x) if add else None
        self.cmp += 1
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

    def search(self, x):
        self.found = False
        self.visit(self.root, x, False)
        return self.found

    def insert(self, x):
        self.found = False
        self.root = self.visit(self.root, x, True)

    def collect(self, p, lo, hi, out):
        if p:
            self.range_cmp += 2
            if p.key > lo:
                self.collect(p.child[0], lo, hi, out)
            if lo <= p.key <= hi:
                out.append(p.key)
            if p.key < hi:
                self.collect(p.child[1], lo, hi, out)

    def range_query(self, lo, hi):
        out = []
        self.range_cmp = 0
        self.collect(self.root, lo, hi, out)
        return out
