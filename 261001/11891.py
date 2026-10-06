
def merge_sort(lst):
    global cnt
    if len(lst) <= 1:
        return lst

    # 먼저, 분할!
    mid = len(lst)//2
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])   # 이제, 정렬 완!

    if left[-1] > right[-1]:
        cnt += 1

    # 그 다음, 병합!
    result = []
    left_point = right_point = 0
    while left_point < len(left) and right_point < len(right):
        if left[left_point] <= right[right_point]:
            result.append(left[left_point])
            left_point += 1
        else:
            result.append(right[right_point])
            right_point += 1

    result.extend(left[left_point:])
    result.extend(right[right_point:])

    return result


T = int(input())
for tc in range(1, T+1):
    N = int(input())
    List = list(map(int, input().split()))

    cnt = 0

    sorted_arr = merge_sort(List)

    # 리스트를 분할한다.
    # 시작점과 끝점을 변수정의한다.
    # if 비교해서 왼쪽 마지막 원소가 오른쪽 마지막 원소보다 크다면 누적합.

    print(f"#{tc} {sorted_arr[N//2]} {cnt}")