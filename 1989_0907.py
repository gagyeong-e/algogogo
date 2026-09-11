import sys
sys.stdin = open('1989_sample.txt')

T = int(input())
for tc in range(1, T+1):

    txt = input()

    ans = 0
    if txt == txt[::-1]:    # 회문이라면 ->> 문자열을 역순으로 재정의. 했을 때도 동일
        ans += 1
    print(f'#{tc} {ans}')