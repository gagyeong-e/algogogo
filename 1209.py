import sys
sys.stdin = open("1209_sample.txt") 

for check1 in range(10):
    tc = int(input())   # 테스트케이스 번호(10개로 범위)

    arr = [[0]*100 for _ in range(100)]
    ans = 0     # 젤 큰놈만 남기면 되는 거라 -> 덮어써도 됨(?) / 아싸리 과정 중에 다 '비교'를 하면서 내려오니까 / 그때그때 큰 거만 남기는 넉김으로.

    for r in range(100):  # 행 하나씩
        arr[r] = list(map(int, input().split()))
        
    for r in range(100):
        s = 0
        for c in range(100):    # 각 행의 합
            s += arr[r][c]
        if ans < s :      # 저장하려는 변수를 왼쪽에. 가독성 좋게.
            ans = s
    
    for c in range(100):
        s_c = 0
        for r in range(100):    # 각 열의 합
            s_c += arr[r][c]
        if ans < s_c:     
            ans = s_c
    
    s_d = 0        
    for d in range(100):    # 대각선은 행|열 합 때 순회랑 달라
        s_d += arr[d][d]
    if ans < s_d:
        ans = s_d
    
    s_du = 0              
    for k in range(100):
        s_du += arr[k][99-k]
    if ans < s_du:
        ans = s_du
    
    print(f"#{tc} {ans}")