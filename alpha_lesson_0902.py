# for문
N = 5
# arr = []
# for _ in range(N):
#     arr.append([0]*5)

# list comprehension
arr = [[0]*N for _ in range(N)]      # 2차원 배열 생성

# 행우선 순회 -> 행 번호를 우선 선택하고
# 열번호를 생성해서 순회한다
cnt = 1
for r in range(N):
    for c in range(N):
        arr[r][c] = cnt
        cnt += 1
# ---------------------------------
for row in arr:
    print(*row) # * : unpack (리스트 말고 ? 풀어서)

# ===================================
# 열우선 순회 -> 열 번호를 우선 선택하고         ???????????????????????
# 행번호를 생성해서 순회한다
cnt = 1
for c in range(N):
    for r in range(N):
        arr[r][c] = cnt
        cnt += 1
# ---------------------------------
for row in arr:
    print(*row) # * : unpack (리스트 말고 ? 풀어서)

# ===================================
# \ 대각
for r in range(N):
    arr[r][r] = 1

# N, r을 가지고 패턴 만들기@
# / 대각
for r in range(N):
    arr[r][N-1-r] = 2  # 행은 그대로 가지만, 열은 -1씩 줄어드니까

# 대각의 합을 구하시오 -> 짝수일 경우엔 정가운데 안겹치고, 홀수는 겹침.
# 지그재그: if문으로 짝홀일 경우 나눠서 하기

# ===================================
# 구간합 (★(★(★ 2차원 배열ver.
# 1. 좌상단, 우하단(의 좌표를 알기)
r1, c1 = 1, 1   # 좌상단 좌표
r2, c2 = 3, 4   # 우하단 좌표

for r in range(r1, r2+1):    # 행번호 만들기
    for c in range(c1, c2+1):
        arr[r][c] = 1

# 2. 좌상단 좌표, 높이(행크기), 너비(열크기)
r1, c1 = 1, 1
h, w = 3, 4
for r in range(r1, r1+h):
    for c in range(c1, c1+w):
        arr[r][c] = 2