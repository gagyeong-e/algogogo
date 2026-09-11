# T = int(input())
# for tc in range(1, T+1):
#     s = input()
#
#     # for 문자열을 두개씩(구간) 순회
#     #     if 해당 구간이 동일문자 중복:
#     #         pop해서 s 갱신
#     stack = []
#     for ch in s:
#         if not stack:
#             stack.append(ch)
#         elif
#
#     ans = len(s)
#
#     print(f"#{tc} {ans}")

# ==============================================

def f(i, N):    # 배열의 모든 우너소를 출력하는 함수, i 인덱스, N 배열
    if i == N:
        return
    else:   # else 굳이 안써도 돼
        print(A[i])
        f(i+1, N)

A = [1,2,3]
f(0,3)