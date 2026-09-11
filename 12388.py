import sys
sys.stdin = open("12388_sample.txt")

T = int(input())
for tc in range(1, T+1):  #@
    N = int(input())    # 칠할 영역의 개수
    arr = [[0] * 10 for _ in range(10)]  # 10*10격자  # tc마다 리셋 (해당 줄의 위치)
    # for row in arr:
    #     print(*row)

    for _ in range(N):
        r1, c1, r2, c2, color = map(int, input().split())
        for r in range(r1, r2+1):
            for c in range(c1, c2+1):
                arr[r][c] += color

    cnt = 0
    for check1 in range(10):
        for check2 in range(10):
            if arr[check1][check2] == 3:    # 동일한 색은 겹치지 않는다고 주어졌으므로(문제에)
                cnt += 1

    # 출력
    print(f"#{tc} {cnt}")