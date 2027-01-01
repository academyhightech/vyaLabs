class SortedCatalog:
    def __init__(self):
        self.data = [0]
        self.size = 0

    def lower_bound(self, key):
        lo, hi = 0, self.size
        while lo < hi:
            mid = lo + (hi - lo) // 2
            if self.data[mid] < key:
                lo = mid + 1
            else:
                hi = mid
        return lo

    def insert(self, key):
        pos = self.lower_bound(key)
        copies = shifts = 0
        if self.size == len(self.data):
            larger = [0] * (2 * self.size)
            for i in range(self.size):
                larger[i] = self.data[i]
                copies += 1
            self.data = larger

        for i in range(self.size, pos, -1):
            self.data[i] = self.data[i - 1]
            shifts += 1
        self.data[pos] = key
        self.size += 1
        return pos, copies, shifts


if __name__ == "__main__":
    catalog = SortedCatalog()
    for key in [12, 41, 73, 41, 30]:
        print(*catalog.insert(key))
