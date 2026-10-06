import sys; sys.stdin = open('29638.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    numbers = list(map(int, input().split()))

    # 초기값을 애초에 1로 뒀다가 (건들부분 최소화시키는 게 굿)
    #  1이 안되는 경우(반례)들만 찾아서 0으로 바꾸기.

    ans = 1
    for i in range(N-1):
        if (numbers[i] <= numbers[i+1]) and N != 1:
            ans = 0

    print(f"#{tc} {ans}")
