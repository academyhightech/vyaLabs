def measure(left, right, target):
    scans = hits = 0
    for book in left:
        scans += 1
        if book == target:
            hits += 1

    pairs = matches = 0
    for book in left:
        for other in right:
            pairs += 1
            if book == other:
                matches += 1
    return scans, hits, pairs, matches


if __name__ == "__main__":
    print(*measure([41, 12, 41], [41, 41, 9], 41))
