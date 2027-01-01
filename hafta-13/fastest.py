from heapq import heappop, heappush


def fastest(graph, start, goal):
    if any(w < 0 for row in graph for _, w in row):
        return "invalid"
    dist = [float("inf")] * len(graph)
    parent = [-1] * len(graph)
    dist[start] = 0
    queue = [(0, start)]
    while queue:
        cost, u = heappop(queue)
        if cost != dist[u]:
            continue
        if u == goal:
            path = []
            while u != -1:
                path.append(str(u))
                u = parent[u]
            return f"{cost} " + " ".join(reversed(path))
        for v, weight in graph[u]:
            candidate = cost + weight
            if candidate < dist[v]:
                dist[v] = candidate
                parent[v] = u
                heappush(queue, (candidate, v))
    return "none"


def network(wait):
    return [[(1, 5), (2, 18)], [(2, 6 + wait)], []]


if __name__ == "__main__":
    for wait in (0, 6, 7, 8):
        print(fastest(network(wait), 0, 2))
