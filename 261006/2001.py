import sys; sys.stdin = open("2001.txt")

T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    ma = 0
    for r in range(N-M+1):
        for c in range(N-M+1):
            Sum = 0
            for kill_r in range(r, r+M):
                for kill_c in range(c, c+M):
                    Sum += arr[kill_r][kill_c]
                    if ma < Sum:
                        ma = Sum

    print(f"#{tc} {ma}")