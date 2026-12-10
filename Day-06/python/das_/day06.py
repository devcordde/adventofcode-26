import math
from collections import defaultdict, deque


def orient_grid(coords, known):
    n = len(coords)
    transforms = [
        lambda r, c: (r, c),
        lambda r, c: (c, n - 1 - r),
        lambda r, c: (n - 1 - r, n - 1 - c),
        lambda r, c: (n - 1 - c, r),

        lambda r, c: (r, n - 1 - c),
        lambda r, c: (n - 1 - c, n - 1 - r),
        lambda r, c: (n - 1 - r, c),
        lambda r, c: (c, r),
    ]

    positions: dict[int, tuple[int, int]] = {
        node: (r, c)
        for r, row in enumerate(coords)
        for c, node in enumerate(row)
    }

    point = list(known.items())[0][0]
    for transformer in transforms:
        r, c = transformer(*positions[point])
        dr = known[point][0] - r
        dc = known[point][1] - c
        if all((transformer(*positions[node])[0] + dr, transformer(*positions[node])[1] + dc) == coordinate for
               node, coordinate in known.items()):
            return [[coords[nexr][nexc] for nexc in range(n)] for nexr in range(n)], (dr, dc), transformer


def get_coordinate(coords, node, offset, transform):
    positions = {
        node_id: (r, c)
        for r, row in enumerate(coords)
        for c, node_id in enumerate(row)
    }
    r, c = transform(*positions[node])
    return r + offset[0], c + offset[1]


def bfs(edges: dict[int, list[int]], start: int, end: int) -> tuple[int, ...]:
    todo: deque[tuple[int, tuple[int, ...]]] = deque([(start, ())])
    visited: set[int] = set()

    while todo:
        node, path = todo.popleft()

        if node == end:
            return (*path, node)

        if node in visited:
            continue
        else:
            visited.add(node)

        for nxt in edges[node]:
            if nxt not in path:
                todo.append((nxt, (*path, node)))


s = open("input.txt").read().split("\n")
nodes = set()
edges: dict[int, list[int]] = defaultdict(list)
known = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35)
}

for line in s:
    parts = line.split("-")
    node1 = int(parts[0])
    nodes.add(node1)
    for mmdf in parts[1].split(","):
        node2 = int(mmdf)
        nodes.add(node2)
        edges[node1].append(node2)
        edges[node2].append(node1)

corners = sorted(edges.items(), key=lambda x: len(x[1]), reverse=False)[:4]
corner1 = corners[0][0]
l = int(math.sqrt(len(nodes)))
coords = [[0 for _ in range(l)] for _ in range(l)]
coords[0][0] = corner1
pathes1 = [s for s in [bfs(edges, corner1, cornerx[0]) for cornerx in corners] if len(s) == l]
corner2 = pathes1[0][-1]
path1 = pathes1[1]
coords[l - 1][0] = corner2
pathes2 = [s for s in [bfs(edges, corner2, cornerx[0]) for cornerx in corners] if len(s) == l]
path2 = [p for p in pathes2 if p[-1] != corner1][0]
for i in range(l):
    path = bfs(edges, path1[i], path2[i])
    for j in range(l):
        coords[i][j] = path[j]

half = len(coords) // 2
print("Part 1:", coords[half][half])

oriented, offset, transform = orient_grid(coords, known)
print("Part 2:", ",".join(map(str, get_coordinate(coords, 2026, offset, transform))))
