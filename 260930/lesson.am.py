arr = ['A', 'B', 'C']
n = len(arr)

for tar in range(1 << n):     # 부분집합의 개수만큼 머시기..
    answer = []
    for i in range(n):
        if tar & 1:   # if tar & 0x1:
            answer.append(arr[i])
        tar >>= 1
    print(answer)