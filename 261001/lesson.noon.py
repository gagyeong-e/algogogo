arr = [69, 10, 30, 2, 16, 8, 32, 21]

def merge_sort(lst):
    print(lst)
    if len(lst) <= 1:
        return  # 길이가 1개일때, 끊겠다. (1개면 정렬할 게 없으니까, 끝난 거라고 보는 것)

    # 분할 하기(2개로)
    mid = len(lst) >> 1     # len(lst) // 2
    left = merge_sort(lst[:mid])       # 슬라이싱시, shallow copy됨을 염두(?)
    right = merge_sort(lst[mid:])
    # 왼쪽 파트와 오른쪽 파트가 정렬된 상태
    # 하나로 병합하는 과정
    ret = []
    while left and right:
        if left[0] < right[0]:
            ret.append(left.pop(0))
        else:
            ret.append(right.pop(0))

    ret.extend(left)
    ret.extend(right)

    return ret

merge_sort(arr) = merge_sort(arr)
print(sorted)