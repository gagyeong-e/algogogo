# dr = [-1, 0, 1, 0]
# dc = [0, 1, 0, -1]
#
# ch = '^>v<'
# N = 7
# K = 3
# arr = [[0] * N for _ in range(N)]
# r = c = 2
# # ------------------------
# # 반복문을 이용해서 (r, c)에서 오른쪽 직선 방향의 열값 생성
# arr[r][c] = '*'
# # 오른쪽 dr[1], dc[1]
# for dir in range(4):  # 방향 결정
#     for i in range(1, K + 1):
#         nr = r + dr[dir] * i
#         nc = c + dc[dir] * i
#         if nr < 0 or nr >= N or nc < 0 or nc >= N:
#             break
#
#         arr[nr][nc] = dir + 1
#
# # ------------------------
# for line in arr:
#     print(*line)

# 1이 나오면 cnt += 1
# 0이 나오면 cnt = 0 초기화
# cnt = 0 초기화 해주기 전에 cnt == 3인지 확인하는 조건. 참이면 break

# ============================

# 3 : 테스트케이스
# 4 2 : 사람수, 실력 차이
# 6 4 2 3   : 각 팀원의 실력 수치
# 4 3
# 1 2 3 4
# 4 1
# 1 3 7 5


# 첫번째는 T
# N,K
# 이고
# 문제 이름 야구팀 선정 이런거였다

# 아래 수치는 팀원들의 실력이다
# 제일 높은 친구 6 제일 낮은 친구 2
# 팀구성할때 팀간 실력 차이가 K이하가 되도록 팀을 구성하라
# 이러면 2 랑 6 이랑 안된다

# 6 234 해서 정답이 3

# 1234 는 답이 4

# 1375 는 혼자 밖에 안된다 그래서 답이 1 이다

T = int(input())

for tc in range(1, T + 1):
    N, K = map(int, input().split())
    members_val = sorted(list(map(int, input().split())))
    sub_max = 1
    ans = 1
    for i in range(len(members_val) - 1):
        if K >= abs((members_val[i]) - (members_val[i + 1])):
            sub_max += 1
            if ans < sub_max:
                ans = sub_max
        else:
            sub_max = 1
    print(ans)
