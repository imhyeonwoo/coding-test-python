def solution(order):
    # 보조 컨테이너 벨트 -> LIFO -> stack
    stack = []

    # 컨테이너 벨트에서 현재 나오는 상자 : current
    current = 1

    cnt = 0

    for i, turn in enumerate(order):
        while current < turn:
            stack.append(current)
            current += 1

        if current == turn:
            cnt += 1
            current += 1
        elif stack and turn == stack[-1]:
            stack.pop()
            cnt += 1
        else:
            break

    return cnt