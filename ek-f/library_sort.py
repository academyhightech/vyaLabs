from operator import itemgetter

if __name__ == "__main__":
    records = [(key, pos) for pos, key in enumerate([41, 12, 73, 30, 41, 18, 90, 5])]
    by_key = sorted(records, key=itemgetter(0))
    print(*(f"{key}@{pos}" for key, pos in by_key))
    loans = [("Kaya", 3), ("Acar", 1), ("Kaya", 1), ("Acar", 3)]
    loans.sort(key=itemgetter(1))
    loans.sort(key=itemgetter(0))
    print(*(f"{name}:{day}" for name, day in loans))
