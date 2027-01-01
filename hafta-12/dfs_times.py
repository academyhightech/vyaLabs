def depth_first(graph):
    found, done, back = {}, {}, []
    clock = 0

    def visit(u):
        nonlocal clock
        clock += 1
        found[u] = clock
        for v in graph[u]:
            if v not in found:
                visit(v)
            elif v not in done:
                back.append((u, v))
        clock += 1
        done[u] = clock

    for u in range(len(graph)):
        if u not in found:
            visit(u)
    return found, done, back


def topological(graph):
    _, done, back = depth_first(graph)
    return None if back else list(done)[::-1]


if __name__ == "__main__":
    network = [[1, 2], [3], [4], [0, 4], [], [2]]
    print(depth_first(network)[2], topological(network))
    network[3].remove(0)
    print(depth_first(network)[2], topological(network))
