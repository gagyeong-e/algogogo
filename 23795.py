import sys; sys.stdin = open('23795.txt')

T = int(input())
dr = [-1, 0, 1, 0]  # 하우상좌
dc = [0, 1, 0, -1]

for tc in range(1, T+1):
    N = int(input())
    arr = [list(map(int, input().split())) for _ in range(N)] # N칸의 정보가 N줄에 걸쳐 제공(한줄마다 input())

    for r in range(N):
        for c in range(N):
            if arr[r][c] == 2:
                s_r, s_c = r, c     # 2의 위치
                break             # 한번 찾았으면, 뒤에거 안봐도 되니까 break    # 근데 애초에 2가 하나라서 break 없어도 답은 똑같이 나옴

    for dir in range(4):            # 방향?
        for i in range(1, N):          # 그 방향으로 얼만큼?    # 괴물이 있는 위치는 계산안해도되니 -> 1
            nr = s_r + dr[dir]*i    # 괴물의 시작 위치에서 -> 저만큼 이동
            nc = s_c + dc[dir]*i

            if not (nr < 0 or nr >= N or nc < 0 or nc >= N):     #@ nr 자체가 인덱스 번호니까. nr > N 아니고, N도 포함

                if arr[nr][nc] == 1: # 벽을 만나지 않으면
                    break
                if arr[nr][nc] == 0:  # 경계를 넘어서지 않고,
                    arr[nr][nc] = 2  # 해당 좌표 값을 2로 바꾸기

    ans = 0
    for m_r in range(N):
        for m_c in range(N):
            if arr[m_r][m_c] == 0:
                ans += 1

    print(f"#{tc} {ans}")
