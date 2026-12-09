from collections import deque

# Adjacency List
graph = {i: [] for i in range(6)}

# Edge (undirected)
edges = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (4, 5)]
for u, v in edges:
    graph[u].append(v)
    graph[v].append(u)

# Inisialisasi BFS
visited = set()
queue = deque()

visited.add(0)
queue.append(0)

# Proses BFS
while queue:
    u = queue.popleft()
    print(u, end=" ")

    for v in graph[u]:
        if v not in visited:
            visited.add(v)
            queue.append(v)