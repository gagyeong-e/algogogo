import sys; sys.stdin = open('11902.txt')

from heapq import heappop, heappush

T = int(input())
for tc in range(1, T+1):
    N, E = map(int, input().split())

    G = [[] for _ in range(N+1)]    # 정점번호: 0 ~ N

    for _ in range(E):
        u, v, weight = map(int, input().split())
        # 유향 그래프 u ---weight---> v
        G[u].append((v, weight))    # (정점번호, 가중치)

    D = [0xffffff] * (N+1)  # 초기값 중요하다. (큰 배열 만들어줌)
    D[0] = 0
    Q = [(0, 0)]

    while Q:
        dist, u = heappop(Q)

        if D[u] < dist:
            continue

        for v, weight in G[u]:  # (정점번호, 가중치) 언패킹 # 가중치있는 그래프이므로, 정점&가중치.가 '튜플'로 저장되어 있음 주의
            # 간선 완화
            # 시작점 ------> u ---weight---> v
            if D[v] > dist + weight:    # dist == D[u]
                D[v] = dist + weight
                heappush(Q, (D[v], v))

    print(f"#{tc} {D[N]}")