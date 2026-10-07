from heapq import heappop, heappush

T = int(input())

V, E = map(int, input().split())
G = [[] for _ in range(V+1)]    # 정점번호: 0~V
for _ in range(E):
    u, v, weight = map(int, input().split())
    # MST -> 무방향 그래프에서 하는 것!
    G[u].append((weight, v))
    G[v].append((weight, u))

key = [0xffff] * (V+1)
key[0] = 0  # 임의 시작점 => 0
Q = [(0, 0)]    # (가중치, 정점번호)
visited = [0] * (V+1) # 정점의 트리 포함 여부

while Q:
    cost, u = heappop(Q)
    if visited[u]:
        continue
    visited[u] = 1
    for weight, v in G[u]:  # (가중치, 정점번호) 언패킹
        if key[v] > weight: