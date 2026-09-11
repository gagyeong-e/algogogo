import sys
sys.stdin = open('12393_sample.txt')
T = int(input())
for tc in range(1, T+1):
    str1 = input()
    str2 = input()
    N = len(str1)   # p
    M = len(str2)   # t

    ans = 0     # 초기값
    for i in range(M-N+1):      # start 인덱스(전체 훑으려고)
        for j in range(N):      # window 문자열 길이만큼 ?
            if str1[j] != str2[i+j]:        # 패턴
                break

        else:
            ans = 1

    print(f"#{tc} {ans}")