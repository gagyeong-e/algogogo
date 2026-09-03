import sys
sys.stdin = open("12386_input.txt") 

T = int(input())
for tc in range(1, T+1):
    N = int(input())
    num = int(input())
    
    # 풀이 시작
    lst = []
    while num > 0:         # while문 : 조건이 참일 동안 실행.  (거짓이 되는 순간, break)
        lst.append(num % 10)
        num //= 10
    # print(cnt)    # 중간 확인
    
    ma = lst[0]
    for i in range(len(lst)):   # lst길이 != N 일 경우, 인덱스에러(인덱스 범위 넘어서 접근; lst엔 4개뿐인데 N은 5일경우 맞춰줄 짝꿍이 없어서 에러)
        if ma <= lst[i]:
            ma = lst[i]
            
    cnt = [0] * (ma+1)  # +1 주의. 안하면 또 list index out of range.
    
    for j in lst:   # cnt 아님 주의. 인덱스 번호 하나씩 가져오는 거 아님. 그러려면 range(len())
        cnt[j] += 1    
    # print(cnt)  # 배열 만들어줄때, 값 자체를 인덱스로 쓸거니까. 0부터 시작하는 인덱스의 특징 반영해서 배열의 개수도 설정해줄 것.
            
    mma = cnt[0]
    s_mma = 0
    for k in range(len(cnt)):   # in 뒤에 냅다 cnt 하면 개수만큼 반복 안되고 리얼 값이 나와버림
        if mma <= cnt[k]:
            mma = cnt[k]
            s_mma = k
             
    
    # 출력
    print(f"#{tc} {s_mma} {mma}")