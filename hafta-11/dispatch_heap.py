class DispatchHeap:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity")
        self.data = [None] * capacity
        self.size = self.serial = 0

    def offer(self, priority, label):
        if self.size == len(self.data):
            return False
        item = (priority, self.serial, label)
        self.serial += 1
        i = self.size
        self.size += 1
        while i > 0:
            parent = (i - 1) // 2
            if self.data[parent] <= item:
                break
            self.data[i] = self.data[parent]
            i = parent
        self.data[i] = item
        return True

    def poll(self):
        if self.size == 0:
            return None
        first = self.data[0]
        self.size -= 1
        last = self.data[self.size]
        self.data[self.size] = None
        if self.size:
            i = 0
            while i < self.size // 2:
                child = 2 * i + 1
                if child + 1 < self.size and self.data[child + 1] < self.data[child]:
                    child += 1
                if last <= self.data[child]:
                    break
                self.data[i] = self.data[child]
                i = child
            self.data[i] = last
        return first[2]


if __name__ == "__main__":
    queue = DispatchHeap(4)
    queue.offer(2, "Z")
    queue.offer(1, "B")
    queue.offer(2, "A")
    queue.offer(1, "D")
    print(queue.poll(), queue.poll(), queue.poll(), queue.poll())
