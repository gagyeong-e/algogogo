import sys; sys.stdin = open('12396_sample.txt')

T = int(input())
for tc in range(1, T+1):
    line = input()

    ans = 1
    stack = []
    for ch in line:

        if ch in '({':      # 여는괄호 -> 넣기
            stack.append(ch)

        elif ch in ')}':    # 닫는괄호 -> 검사(pop해온거랑)
            if not stack:   # not False => True     # stack이 비어있다면~
                ans = 0
            else:
                top = stack.pop()
                if not (((top == '(') and (ch == ')')) or ((top == '{') and (ch == '}'))):
                    ans = 0

    if stack:   # 다 끝난 후에 마지막으로 체크하는 거니 -> 들여쓰기 위치가 여기.(for문 끝난)
        ans = 0

    print(f"#{tc} {ans}")
