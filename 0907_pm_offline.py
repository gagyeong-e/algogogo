p = "CATTCCCTGCGCCGC"      # pattern
t = "ATTTGTGCATGTTTGAGCTCATTCCCTGCGCCGCTTTACGTACGAGAAACTGAACGTACCTACGACATTCCCTGCGCCGCCACCCGCTTTTTGAA"

N, M = len(t), len(p)

# 패턴이 존재할 수 있는 모든 시작위치만큼 반복
    # text에서 시작위치i, 길이M인 부분문자열과 패턴을 비교



## 여러개 찾을 때는 while (for문은 하나씩)
i = 0
    while i <= N-M:
        for j in range(0, M):
            if t[i + j] != p[j]:
                i += 1
                break       # 불일치를 비교하면, 더 이상 비교할 필요가 없으니 !=
        else:
            # 패턴을 찾았다.
            print('패턴 찾음', p[i: i+M])
            i += M


# for i in range(M-N+1):
    #     for j in range(N):
    #         if str2[i + j] != str1[j]:
    #             print(0)
    #         else:
    #             print(1)
