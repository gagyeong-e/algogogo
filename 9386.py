import sys; sys.stdin = open("9386.txt")

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    seq = int(input())

    sum = 0
    max = 0
    for i in range(N):
        num = seq % 10
        seq = seq // 10
        if num == 1:
            sum += 1
            if max < sum:
                max = sum
        else:
            sum = 0

    print(f"#{tc} {max}")