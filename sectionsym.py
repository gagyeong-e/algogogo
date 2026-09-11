import sys
sys.stdin = open("section.txt")

T = int(input())    # test case 수
for tc in range(1, T+1):
    N = int(input())    # 카드 수
    num = input()   # 숫자 자리 수

    cnt = [0]*N
    for i in range(N):
        if i in cnt:
            cnt[i] += 1
        else:
            cnt[i] = 1

        if cnt
    # print(f"#{tc} {ma} {i}")

# 임시배열 생성
# 그 배열의 크기가
# 주어진 리스트에서 최댓값을 담을 수 있을만큼.
#
# 빈박스 만들고
# 그 빈박스에 +1씩

