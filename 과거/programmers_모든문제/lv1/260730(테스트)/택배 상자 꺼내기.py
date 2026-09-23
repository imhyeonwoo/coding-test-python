# ====================== 풀이 1 ======================
def solution(n, w, num):
    boxes = []
    number = 1

    # 1. 상자를 2차원 배열에 실제로 쌓기
    while number <= n:
        row = []

        for _ in range(w):
            if number <= n:
                row.append(number)
                number += 1
            else:
                row.append(0)

        # 홀수 인덱스 층은 오른쪽 → 왼쪽으로 놓이므로 뒤집기
        if len(boxes) % 2 == 1:
            row.reverse()

        boxes.append(row)

    # 2. num의 위치 찾기
    target_row = 0
    target_col = 0

    for row in range(len(boxes)):
        for col in range(w):
            if boxes[row][col] == num:
                target_row = row
                target_col = col
                break

    # 3. num부터 같은 열의 위쪽 상자 세기
    answer = 0

    for row in range(target_row, len(boxes)):
        if boxes[row][target_col] != 0:
            answer += 1

    return answer

# ====================== 풀이 2 ======================
def solution(n, w, num):
    target_row = (num - 1) // w
    position = (num - 1) % w

    # num 상자의 실제 세로 열
    if target_row % 2 == 0:
        target_col = position
    else:
        target_col = w - 1 - position

    answer = 0
    max_row = (n - 1) // w

    # num이 있는 층부터 가장 위층까지 확인
    for row in range(target_row, max_row + 1):
        if row % 2 == 0:
            box_num = row * w + target_col + 1
        else:
            box_num = row * w + (w - target_col)

        # 마지막 층은 상자가 전부 차 있지 않을 수 있음
        if box_num <= n:
            answer += 1

    return answer