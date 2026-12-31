def first_index(catalog, target):
    for index, book_id in enumerate(catalog):
        if book_id == target:
            return index
    return -1


if __name__ == "__main__":
    print(first_index([41, 12, 41, 73], 41))
