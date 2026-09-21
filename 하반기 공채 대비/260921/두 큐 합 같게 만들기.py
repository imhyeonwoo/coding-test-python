from collections import deque

def solution(queue1, queue2):
    total = sum(queue1) + sum(queue2)

    if total % 2 == 1:
        return -1

    q1 = deque(queue1)
    q2 = deque(queue2)

    target = total // 2
    sum1 = sum(queue1)   # q1의 현재 합계
    count = 0

    n = len(queue1)

    for _ in range(6 * n):

        if sum1 == target:
            return count

        # q1 합이 target보다 작은 경우
        if sum1 < target:
            if not q2:
                return -1

            x = q2.popleft()
            q1.append(x)
            sum1 += x

        # q1 합이 target보다 큰 경우
        else:
            if not q1:
                return -1

            x = q1.popleft()
            q2.append(x)
            sum1 -= x

        count += 1

    return -1