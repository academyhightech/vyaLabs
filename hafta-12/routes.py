from collections import deque


def dfs(graph, u, seen):
    seen[u] = True
    for v in graph[u]:
        if not seen[v]:
            dfs(graph, v, seen)


def routes(graph, start, goal):
    parent = [-1] * len(graph)
    parent[start] = start
    queue = deque([start])
    while queue:
        u = queue.popleft()
        for v in graph[u]:
            if parent[v] == -1:
                parent[v] = u
                queue.append(v)

    seen = [False] * len(graph)
    dfs(graph, start, seen)
    missing_bfs = [i for i, p in enumerate(parent) if p == -1]
    missing_dfs = [i for i, found in enumerate(seen) if not found]
    path = []
    if parent[goal] != -1:
        v = goal
        while v != start:
            path.append(v)
            v = parent[v]
        path.append(start)
        path.reverse()
    return f"{missing_bfs} | {missing_dfs} | {path}"


if __name__ == "__main__":
    network = [[1, 2], [3], [4], [0, 4], [], [2]]
    print(routes(network, 0, 4))
