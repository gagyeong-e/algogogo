# union-find set => 자료구조
# 저장소 + 연산
N = 5
p = [i for i in range(N+1)]   # 트리 저장

# # x를 원소로 갖는 집합 생성 <-- 이건 굳이 구현 하지 x
# def make_set(x):
#     p[x] = x    # 나의 부모는 내가 되는(자기자신을 가리킴)

# x가 속한 집합을 찾는다. x가 속한 트리의 루트를 찾는다.
def find_set(x):
    while x != p[x]:
        x = p[x]
    return x

# x가 속한 집합 + y가 속한 집합을 합친다.
def union(x, y):
    a = find_set(x)
    b = find_set(y)
    if a == b:
        return  # 이미 같은 집합이면 합칠 필요 없음

    # 합집합 => 트리 합친다.
    p[b] = a # 혹은 p[a]=b

union(1, 2)



# ========================================================================
T = int(input())
N, M = map(int, input().split())
p = [i for i in range(N+1)]   # 트리 저장

# x가 속한 집합을 찾는다. x가 속한 트리의 루트를 찾는다.
def find_set(x):
    while x != p[x]:
        x = p[x]
    return x

edges = list(map(int, input().split())

for i in range(0, M*2, 2):
    x, y = edges[i], edges[i+1]
    a = find_set(x)
    b = find_set(y)
    if a == b:
        continue

    p[b] = a
    ans -= 1

print(ans)

