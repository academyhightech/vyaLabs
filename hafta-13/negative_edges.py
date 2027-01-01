def cheapest(graph, start):
    infinity = float("inf")
    dist = [infinity] * len(graph)
    dist[start] = 0
    for _ in range(len(graph)):
        changed = False
        for u, row in enumerate(graph):
            for v, weight in row:
                if dist[u] + weight < dist[v]:
                    dist[v] = dist[u] + weight
                    changed = True
        if not changed:
            return dist
    return None


if __name__ == "__main__":
    offers = [[(2, 2), (1, 5)], [(2, -4)], []]
    print(cheapest(offers, 0))
    offers[2].append((1, 3))
    print(cheapest(offers, 0))
