from merge_sort import merge


def merge_sort_bottom_up(a):
    n = len(a)
    temp = [None] * n
    comparisons = moves = 0
    width = 1
    while width < n:
        for lo in range(0, n - width, 2 * width):
            step = merge(a, temp, lo, lo + width, min(lo + 2 * width, n))
            comparisons += step[0]
            moves += step[1]
        width *= 2
    return comparisons, moves


def natural_merge_sort(a):
    n = len(a)
    temp = [None] * n
    comparisons = moves = 0

    def run_end(start):
        nonlocal comparisons
        end = start + 1
        while end < n:
            comparisons += 1
            if a[end][0] < a[end - 1][0]:
                break
            end += 1
        return end

    while True:
        lo, merged = 0, False
        while lo < n:
            mid = run_end(lo)
            if mid == n:
                break
            hi = run_end(mid)
            step = merge(a, temp, lo, mid, hi)
            comparisons += step[0]
            moves += step[1]
            lo, merged = hi, True
        if not merged:
            return comparisons, moves


class Node:
    __slots__ = ("record", "next")

    def __init__(self, record, next=None):
        self.record = record
        self.next = next


def merge_sort_list(head):
    if head is None or head.next is None:
        return head, 0
    slow, fast = head, head.next
    while fast is not None and fast.next is not None:
        slow, fast = slow.next, fast.next.next
    right, slow.next = slow.next, None
    left, left_cost = merge_sort_list(head)
    right, right_cost = merge_sort_list(right)
    comparisons = left_cost + right_cost
    first = tail = Node(None)
    while left is not None and right is not None:
        comparisons += 1
        if left.record[0] <= right.record[0]:
            tail.next, left = left, left.next
        else:
            tail.next, right = right, right.next
        tail = tail.next
    tail.next = left if left is not None else right
    return first.next, comparisons


if __name__ == "__main__":
    keys = [41, 12, 73, 30, 41, 18, 90, 5]
    for sort in (merge_sort_bottom_up, natural_merge_sort):
        records = [(key, pos) for pos, key in enumerate(keys)]
        print(*sort(records), *(f"{key}@{pos}" for key, pos in records))
    head = None
    for pos in range(len(keys) - 1, -1, -1):
        head = Node((keys[pos], pos), head)
    head, cost = merge_sort_list(head)
    row = []
    while head is not None:
        row.append(f"{head.record[0]}@{head.record[1]}")
        head = head.next
    print(cost, 0, *row)
