def knapsack(items, capacity):
    best = [[0] * (capacity + 1)]
    for weight, value in items:
        above = best[-1]
        row = above.copy()
        for w in range(weight, capacity + 1):
            row[w] = max(above[w], value + above[w - weight])
        best.append(row)

    chosen = []
    w = capacity
    for i in range(len(items), 0, -1):
        if best[i][w] != best[i - 1][w]:
            chosen.append(i - 1)
            w -= items[i - 1][0]
    return best, chosen[::-1]


if __name__ == "__main__":
    table, chosen = knapsack([(2, 5), (3, 7), (4, 9)], 7)
    print(table[-1][-1], chosen)
