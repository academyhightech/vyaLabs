def best_value(items, capacity):
    memo = {}

    def best(i, w):
        if i == 0:
            return 0
        if (i, w) not in memo:
            weight, value = items[i - 1]
            result = best(i - 1, w)
            if weight <= w:
                result = max(result, value + best(i - 1, w - weight))
            memo[i, w] = result
        return memo[i, w]

    return best(len(items), capacity), len(memo)


if __name__ == "__main__":
    print(*best_value([(2, 5), (3, 7), (4, 9)], 7))
    print(*best_value([(2, 4), (2, 5), (2, 6)], 4))
