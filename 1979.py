import sys; sys.stdin = open('1979.txt')

T = int(input())
for tc in range(1, T+1):
    N, K = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    # 풀이 시작
    # for arr을 행우선 순회
    #     if 1이면
    #       cnt += 1,
    #     else # 0이면
    #         if cnt == 3:
    #           ans += 1
    #         else:     # 앞에서 cnt가 3이 아니라면 0으로 초기화 ㄱㄱ
    #           cnt = 0으로 초기화

    # for arr을 열우선 순회
    #     if K개만큼 연속된 1이 있으면
    #         카운트 += 1
    # 행우선순회꺼 복붙하시기

    ans1 = 0     # 길이가 K인 단어를 찾았을 때마다 카운팅
    for r in range(N):          # 행 인덱스
        cnt1 = 0        # 1이면 더할 곳
        for c in range(N):      # 그 행의 열 인덱스
            if arr[r][c] == 1:  # 해당 좌표가 1이면
                cnt1 += 1
            else:
                if cnt1 == K:    # 연속된 K개만큼 1이 있다면
                    ans1 += 1    # 단어가 들어갈 수 있는 자리수에 +1
                cnt1 = 0     # cnt가 K가 아니면 0으로 초기화

        if cnt1 == K:                # 마지막에 혹시 걸쳐서 cnt == 3이 되는 경우, for c에는 ans += 1이 없어서 . 써줌 !
            ans1 += 1

    ans2 = 0
    for r in range(N):
        cnt2 = 0
        for c in range(N):
            if arr[c][r] == 1:
                cnt2 += 1
            else:
                if cnt2 == K:
                    ans2 += 1
                    temp = ans2
                cnt2 = 0

        if cnt2 == K:   #@ 들여쓰기!! for r에서 해야 하니까
            ans2 += 1

    ans = ans1 + ans2
    # 출력
    print(f"#{tc} {ans}")
































    # for row in arr:   # 중간 확인
    #     print(*row)

    # 풀이 시작
    # for arr을 행우선 순회
    #     if K개만큼 연속된 1이 있으면
    #         카운트 += 1
    #@ (if )else를 쓸 때는 진짜 "반례"가 없나? 를 정확히 생각 (else 남용 지양)

    # for arr을 열우선 순회
    #     if K개만큼 연속된 1이 있으면
    #         카운트 += 1

    # for r in range(N):  # 행을 골라
    #     for c in range(N):  # 그 행의 열을 골라    # 주석. 박아놔. 헷갈리지 않게.
    #         cnt1 = 0
    #
    #         for parted_window in range(c, c+K+1):   # c(시작점)부터 K칸 만큼 반복 == K개만큼 연속된
    #             if arr[r][c + parted_window] == 1:
    #                 cnt1 += 1
    #
    # for r in range(N):      # 행idx 골라 -> arr에는 열 칸에 삽입
    #     for c in range(N):  # 열idx 골라 -> arr에는 행 칸에 삽입
    #         cnt2 = 0
    #
    #         for parted_window in range(r, r+K+1):
    #             if arr[c + parted_window][r] == 1:
    #                 cnt2 += 1













    #@ 질문 -> while 쓰는 방법도 있나.
    # for r in range(N):  # 행을 골라
    #     for c in range(N):  # 그 행의 열을 골라    # 주석. 박아놔. 헷갈리지 않게.
    #         cnt1 = 0
    #         while (c + parted_window) <= N:
    #             for parted_window in range(K):
    #                 if arr[r][c + parted_window] == 1:
    #                     cnt1 += 1