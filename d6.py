from collections import defaultdict

IN = open("in.txt").read().splitlines()


graph = defaultdict(set)
for line in IN:
    a, rest = line.split("-")
    connex = rest.split(",")
    for b in connex:
        graph[a].add(b)
        graph[b].add(a)

def bfs(node):
    q = [(node, 0)]
    visited = set([node])
    while q:
        node, dist = q.pop(0)
        for connex in graph[node]:
            if connex in visited:
                continue
            visited.add(connex)
            q.append((connex, dist + 1))
    return dist


node_dist = {}
for node in graph:
    node_dist[node] = bfs(node)


print(min(node_dist.items(), key=lambda x: x[1]))

# part 2

corners = sorted(node_dist.items(), key=lambda x: x[1])[-4:]

coord = {"1": (47,30), "2": (29,59), "3": (56,35)}

X = corners[2][0]
Y = corners[1][0]
O = corners[0][0]

def dfs_dist(a, b):
    q = [(a, 0)]
    visited = set([a])
    while q:
        node, dist = q.pop(0)
        for connex in graph[node]:
            if connex in visited:
                continue
            if connex == b:
                return dist + 1
            visited.add(connex)
            q.append((connex, dist + 1))
    return None


Y_MAX = dfs_dist(Y, O)
X_MAX= dfs_dist(O, X)

O1 = dfs_dist(O, "1")
X1 = dfs_dist(X, "1")
Y1 = dfs_dist(Y, "1")

O2026 = dfs_dist(O, "2026")
X2026 = dfs_dist(X, "2026")
Y2026 = dfs_dist(Y, "2026")

x = (X_MAX - (O2026 - X2026)) // 2
y = (Y_MAX - (O2026 - Y2026)) // 2
x1 = (X_MAX - (O1 - X1)) // 2
y1 = (Y_MAX - (O1 - Y1)) // 2

anchor_x, anchor_y = coord["1"]
print((anchor_x + (y - y1), anchor_y + (x - x1)))