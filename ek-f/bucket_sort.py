def bucket_sort(a, k):
    comparisons = moves = 0
    n = len(a)
    for key, _ in a:
        if not 0 <= key < k:
            raise ValueError("key out of range")
    buckets = [[] for _ in range(n)]
    for record in a:
        buckets[record[0] * n // k].append(record)
        moves += 1
    i = 0
    for bucket in buckets:
        for j in range(1, len(bucket)):
            item = bucket[j]
            p = j
            while p > 0:
                comparisons += 1
                if bucket[p - 1][0] <= item[0]:
                    break
                bucket[p] = bucket[p - 1]
                moves += 1
                p -= 1
            bucket[p] = item
            moves += 1
        for record in bucket:
            a[i] = record
            moves += 1
            i += 1
    return comparisons, moves


if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    print(*bucket_sort(records, 100), *(f"{key}@{pos}" for key, pos in records))
