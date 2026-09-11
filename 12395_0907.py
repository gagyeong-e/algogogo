import sys
sys.stdin = open('12395_sample.txt')

T = int(input())
for tc in range(1, T+1):
    str1 = input()
    str2 = input()
    N, M = len(str1), len(str2)

    # 풀이 시작
    dict = {}
    for k in range(N):      # 첫줄의 고유값으로 사전 만들기
        if str1[k] not in dict: # 문자
            dict[str1[k]] = 0 # 인덱스

    for j in range(M):
        if str2[j] in dict:     # 둘째줄 요소값 카운트
            dict[str2[j]] += 1
    print(dict)

    # 출력
    ma = 0
    for m in dict:
        if ma < dict[m]:
            ma = dict[m]

    print(f"#{tc} {ma}")



# ---------------------------------------------------------------------
# 다른 풀이
import sys
sys.stdin = open('12395_sample.txt')

T = int(input())
for tc in range(1, T+1):
    str1 = input()
    str2 = input()
    # str1에서 한 글자씩 가져온다.

    for ch1 in str1:    # XYPV (X->Y ..)
        cnt = 0     # 위 기준 문자가 바뀔때마다 "초기화"
        ma = 0
        for ch2 in str2:    # EOGGXYPVSY (E->O ..)
            if ch1 == ch2:
                cnt += 1
            if ma < cnt:
                ma = cnt
    print(f"#{tc} {ma}")