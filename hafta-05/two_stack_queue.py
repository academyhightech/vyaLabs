"""İki yığınla kuyruk. Python listesi yalnızca sondan ekleme ve çıkarma için kullanılır."""


class TwoStackQueue:
    def __init__(self):
        self.incoming = []
        self.outgoing = []
        self.moves = 0

    def enqueue(self, value):
        self.incoming.append(value)

    def dequeue(self):
        if not self.outgoing:
            while self.incoming:
                self.outgoing.append(self.incoming.pop())
                self.moves += 1
        return self.outgoing.pop() if self.outgoing else None


if __name__ == "__main__":
    queue = TwoStackQueue()
    for reader in (12, 41, 73):
        queue.enqueue(reader)
    print(queue.dequeue(), queue.dequeue(), queue.dequeue())
    print(queue.moves)

    queue = TwoStackQueue()
    for reader in range(1, 9):
        queue.enqueue(reader)
    while queue.dequeue() is not None:
        pass
    print(queue.moves)
