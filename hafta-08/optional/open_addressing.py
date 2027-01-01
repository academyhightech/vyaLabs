"""Seçmeli: doğrusal yoklamalı açık adresleme ve silme işareti."""

EMPTY, DELETED = "–", "×"


class ProbeTable:
    def __init__(self, m):
        self.cells = [EMPTY] * m

    def find(self, key):
        """Bulunan hücreyi (yoksa None) ve yoklanan hücre sayısını verir."""
        m = len(self.cells)
        for step in range(m):
            i = (key + step) % m
            if self.cells[i] == EMPTY:
                return None, step + 1
            if self.cells[i] == key:
                return i, step + 1
        return None, m

    def add(self, key):
        if self.find(key)[0] is not None:
            return False
        m = len(self.cells)
        for step in range(m):
            i = (key + step) % m
            if self.cells[i] in (EMPTY, DELETED):
                self.cells[i] = key
                return True
        raise OverflowError("tablo dolu")

    def remove(self, key, mark=DELETED):
        i, _ = self.find(key)
        if i is None:
            return False
        self.cells[i] = mark
        return True


if __name__ == "__main__":
    for mark in (EMPTY, DELETED):
        table = ProbeTable(7)
        for number in (1, 8, 15):
            table.add(number)
        print(*table.cells, table.find(15))
        table.remove(8, mark)
        print(*table.cells, table.find(15))
