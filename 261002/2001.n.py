import sys; sys.stdin = open("../2001.txt")

T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    Max = 0
    for r in range(N-M+1):
        for c in range(N-M+1):
            cnt = 0
            for kill_r in range(r, r+M):    #@ 시작점 = (r, c) 은 왜 지정 안해주는거에오? 끝만 보면 머하노
                for kill_c in range(c, c+M):   #@ 아 진차 r 무지성 으로 쓰지 말라니가
                    cnt += arr[kill_r][kill_c]
            if Max < cnt:
                Max = cnt

    print(f"#{tc} {Max}")