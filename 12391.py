import sys
sys.stdin = open("12391_sample.txt")

T = int(input())
for tc in range(1, T+1):
    total, A_goal, B_goal = map(int, input().split())

    # 풀이 시작
    l, r = 1, total     # 최초 탐색 범위
    A_cnt = 0
    while l <= r:
        c = int((l + r) / 2)
        if c == A_goal:
            break
        elif c < A_goal:
            l = c   # @여기선 문제 예시에서 l = c 까지만. (ex. c +1 불필요)
        else:
            r = c
        A_cnt += 1

    l, r = 1, total     # (반복시) B할 때 다시 초기화. 변수 처음부터 재설정.
    B_cnt = 0
    while l <= r:
        c = int((l + r) / 2)
        if c == B_goal:
            break
        elif c < B_goal:
            l = c
        else:
            r = c
        B_cnt += 1

    if A_cnt > B_cnt:   # @문제 조건 보면, 횟수가 적을 수록 winner
        ans = "B"
    elif A_cnt < B_cnt:
        ans = "A"
    else:
        ans = "0"

    # 출력
    print(f"#{tc} {ans}")
