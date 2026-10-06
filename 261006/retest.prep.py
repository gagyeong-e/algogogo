T = int(input())
for tc in range(1, T+1):
    N = int(input())
    numbers = list(map(int, input().split()))

    ans = 1
    for i in range(N-1):
        if numbers[i] >= numbers[i+1]:
            ans = 0

    print(f"#{tc} {ans}")



# ================================================



T = int(input())
for tc in range(1, T+1):
    N, M = map(int, input().split())
    arr = [list(map(int, input().split())) for _ in range(N)]

    Min = float('inf')
    for r in range(N-M+1):
        for c in range(N-M+1):
            Sum = 0
            for kill_r in range(r, r+M):
                for kill_c in range(c, c+M):
                    Sum += arr[kill_r][kill_c]
            if Min > Sum:
                Min = Sum



    print(f"#{tc} {Min}")
