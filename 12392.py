import sys
sys.stdin = open("12392_sample.txt")

T = int(input())
for tc in range(1,T+1):
    N = int(input())
    lst = list(map(int,input().split()))

    #풀이
    for i in range(N-1):
        idx = i
        for j in range(i+1, N):     # 초기 lst에서 0번째 요소와 1번째 요소부터 차례로 비교      @코드작성하는 연습할 때, 외워서 짜라는 의미가 아니고, "아이디어"(동작 원리; 알고리즘이 어떻게 돌아가는지)를 그려서 그걸 코드로 표현하는 넉김으로.
            if lst[idx] > lst[j]:   # 최소값 찾기 ->> 오름차순 정렬     @머리속으로 이해(선) ->> 코드로 구현(후)
                idx = j
        lst[i], lst[idx] = lst[idx], lst[i]     # indent 위치
    # print(lst)    # 중간 점검용. tc를 다 봐. 3번째 꺼까지.
    
    # 고려 사항: 특별 정렬의 출력은. 10개까지만.
    arr = []
    for k in range(5):
        arr.append(lst[N-1-k])  # N-1 에서 k를 빼   # 10 9 8 7 6
        arr.append(lst[k])  # 1 2 3 4 5     # for문 안에서, 두 줄 연달아 썼으니까, 건너뛰면서 리스트에 들어갈거니까   @유연하게 폭넓혀서 생각 ㄱㄱ(타인의 코드를 많이 꼭 보시게; 이렇게 풀수도 있구나!)
        
        # (구냥 개인 메모)
        # k = 0~4
        # 음수 인덱스 쓰지마
        # N-k-1    
    # print(arr)
    
    print(f"#{tc}", end=" ")
    for num in arr:     # @arr에서 요소 하나씩 뽑아오는거니까 ->> num
        print(num, end=" ")
    print()     #for문 끝나고. 위치.