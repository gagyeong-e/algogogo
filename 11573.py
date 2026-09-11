import sys;  sys.stdin = open('11573.txt')

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    numbers = list(map(int, input().split()))

    result = []
    for i in numbers:
        if i != 0:
            result.append(i)
        else:
            result.pop()

    ans = 0
    for j in result:
        ans += j

    print(f"#{tc} {ans}")