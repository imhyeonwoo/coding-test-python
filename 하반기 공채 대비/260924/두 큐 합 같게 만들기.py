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
    
    count = 0
    
    for _ in range(3*N):
        
        if sum1 == target:
            return count
        
        elif sum1 < target:
            if q2:
                x = q2.popleft()
                sum1 += x
                q1.append(x)
                count += 1
            else:
                return -1
        
        else:
            if q1:
                x = q1.popleft()
                sum1 -= x
                q2.append(x)
                count += 1
            else:
                return -1
    
    return -1