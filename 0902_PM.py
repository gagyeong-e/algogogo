# delta 활용
    # : 기준 좌표로부터 네 군데 좌표 만들기
    # 우하좌상
N = 7
arr = [[0] * N for _ in range(N)]       # 배열 생성

# 기준점(r, c)     행과 열의 좌표
r, c = 1, 1

dr = [-1, 0, 1, 0]
dc = [0, 1, 0, -1]
K = 3 # 가고 싶은 거리

# 대각선 방향ver.
arr[r][c] = "*"     # 기준점
# dr = [-1, -1, 1, 1]
# dc = [-1, 1, 1, -1]

for i in range(4):  # (방향이 4개니까)     # 방향을 정했다.
    # i => 0(상), 1(우) ...
    # 언니 그리로 가자...
    for j in range(1, K + 1):
        nr = r + dr[i] * j
        nc = c + dc[i] * j
        # 계산 결과값을 배열의 인덱스 사용하기 전에
        # 반드시 "경계 체크" 해야한다.
        # if not (0 <= nr < N and 0 <= nc < N):
        if nr < 0 or nr >= N or nc < 0 or nc >= N:
            break
        arr[nr][nc] = i + 1

# 상우하좌 순서로
arr[r + -1][c +  0] = 1
arr[r +  0][c +  1] = 2
arr[r +  1][c +  0] = 3
arr[r +  0][c + -1] = 4

# -----------------------
for row in arr:
    print(*row)