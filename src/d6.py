from collections import deque
from functools import cache


def solution(input: str) -> int:
    graph = {}

    for line in input.splitlines():
        ll = line.split("-")
        left = ll[0]
        right = ll[1].split(",")

        if left not in graph:
            graph[left] = []
        for r in right:
            if r not in graph:
                graph[r] = []
            graph[left].append(r)
            graph[r].append(left)

    def max_dist(graph=graph, start: str = "") -> int:
        visited = set()
        q = deque([(start, 0)])
        visited.add(start)

        res = 0
        while q:
            (node, dist) = q.popleft()
            res = max(res, dist)

            for next_node in graph[node]:
                if next_node not in visited:
                    visited.add(next_node)
                    q.append((next_node, dist + 1))

        return res

    ans = ""
    shortest = len(graph)
    for node in graph:
        d = max_dist(graph, node)
        if shortest > d:
            ans = node
            shortest = d

    return int(ans)


def unwrap(input: str, target: str, coordinates: dict[str, tuple[int, int]]) -> str:
    graph = {}

    for line in input.splitlines():
        ll = line.split("-")
        left = ll[0]
        right = ll[1].split(",")

        if left not in graph:
            graph[left] = []
        for r in right:
            if r not in graph:
                graph[r] = []
            graph[left].append(r)
            graph[r].append(left)

    @cache
    def dist(start: str, target: str) -> int:
        visited = set()
        q = deque([(start, 0)])
        visited.add(start)

        while q:
            (node, dist) = q.popleft()

            for next_node in graph[node]:
                if next_node == target:
                    return dist + 1
                if next_node not in visited:
                    visited.add(next_node)
                    q.append((next_node, dist + 1))

        return -1

    def plane_dist(x: int, y: int, target: str) -> int:
        (tx, ty) = coordinates[target]
        return abs(tx - x) + abs(ty - y)

    q = deque()
    for n in ["1", "2", "3"]:
        (x, y) = coordinates[n]
        for nb in graph[n]:
            q.append((nb, (x, y)))

    def fits(node: str, x: int, y: int) -> bool:
        if node in coordinates:
            return False

        matches = 0
        for t in coordinates:
            d = dist(node, t)
            pd = plane_dist(x, y, t)
            if d != pd:
                return False
            else:
                matches += 1

            if matches > len(graph) / 2:
                return True

        return True

    while q:
        (node, (prev_x, prev_y)) = q.popleft()
        if node in coordinates:
            continue

        oks = 0
        (x, y) = (0, 0)
        for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            if fits(node, prev_x + dx, prev_y + dy):
                oks += 1
                x = prev_x + dx
                y = prev_y + dy

        if oks == 1:
            coordinates[node] = (x, y)
            for nb in graph[node]:
                q.append((nb, (x, y)))

    ans = coordinates[target]
    return str(ans[0]) + "," + str(ans[1])
