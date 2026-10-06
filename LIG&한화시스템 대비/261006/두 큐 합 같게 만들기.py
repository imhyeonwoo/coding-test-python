from collections import deque

def solution(queue1, queue2):
    N = len(queue1)

    sum1 = sum(queue1)
    sum2 = sum(queue2)
    total = sum1 + sum2

    if total % 2 == 1:
        return -1

    q1 = deque(queue1)
    q2 = deque(queue2)

    target = total // 2
    cnt = 0

    for _ in range(6*N):
        if sum1 == target:
           return cnt

        elif sum1 > target:
            x = q1.popleft()
            q2.append(x)
            sum1 -= x
            cnt += 1

        else:
            x = q2.popleft()
            q1.append(x)
            sum1 += x
            cnt += 1

    return -1