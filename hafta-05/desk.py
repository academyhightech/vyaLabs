class Stack:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity")
        self.data = [None] * capacity
        self.size = 0

    def push(self, value):
        if self.size == len(self.data):
            return False
        self.data[self.size] = value
        self.size += 1
        return True

    def pop(self):
        if self.size == 0:
            return None
        self.size -= 1
        value = self.data[self.size]
        self.data[self.size] = None
        return value


class RingQueue:
    def __init__(self, capacity):
        if capacity < 1:
            raise ValueError("capacity")
        self.data = [None] * capacity
        self.head = self.tail = self.size = 0

    def enqueue(self, value):
        if self.size == len(self.data):
            return False
        self.data[self.tail] = value
        self.tail = (self.tail + 1) % len(self.data)
        self.size += 1
        return True

    def dequeue(self):
        if self.size == 0:
            return None
        value = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % len(self.data)
        self.size -= 1
        return value


if __name__ == "__main__":
    history = Stack(3)
    waiting = RingQueue(3)
    for number in (12, 41, 73):
        history.push(number)
        waiting.enqueue(number)
    print(history.pop(), waiting.dequeue())
    waiting.enqueue(90)
    print(waiting.dequeue(), waiting.dequeue(), waiting.dequeue())
