def sift_down(data, i, size):
    item, drops = data[i], 0
    while i < size // 2:
        child = 2 * i + 1
        if child + 1 < size and data[child + 1] < data[child]:
            child += 1
        if item <= data[child]:
            break
        data[i] = data[child]
        i = child
        drops += 1
    data[i] = item
    return drops


def build(data):
    drops = 0
    for i in range(len(data) // 2 - 1, -1, -1):
        drops += sift_down(data, i, len(data))
    return drops


def heap_sort(data):
    build(data)
    for end in range(len(data) - 1, 0, -1):
        data[0], data[end] = data[end], data[0]
        sift_down(data, 0, end)
    data.reverse()


if __name__ == "__main__":
    waiting = [6, 5, 4, 3, 2, 1]
    print(build(waiting), waiting)
    heap_sort(waiting)
    print(waiting)
