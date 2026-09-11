N = int(input())
arr = [list(map(int, input().split())) for _ in range(N)]

ans = 0 # 대각선의 합을 구할
for i in range(N):
    ans += arr[i][i] + arr[i][N-1-i]
if N%2: # N이 홀수인 경우에만 중심 원소가 겹침
    ans -= arr[N//2][N//2]  # 홀수일 경우, 중간에 있는 게 중복되므로
print(ans)