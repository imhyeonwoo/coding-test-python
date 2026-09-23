'''
https://school.programmers.co.kr/learn/courses/30/lessons/42587
'''
# 막히기 전까지 나의 풀이
from collections import deque

def solution(priorities, location):
    queue = deque(priorities)
    
    order = []
    while queue:
        current = queue[0]
        # print(f"{queue}, current process:{current}")
        if current < max(queue):
            queue.append(current)
            queue.popleft()
        else:
            order.append(current)
            queue.popleft()
'''
프로세스 이름을 어떻게 유지?? -> 이를 해결하지 못함
'''

# 해결 풀이
from collections import deque

def solution(priorities, location):
#     queue = deque()    
#     for index, priority in enumerate(priorities):
#         queue.append((priority, index))
    queue = deque(enumerate(priorities))
    
    order = []
    while queue:
        current_index, current_priority = queue.popleft()
        
        if any(current_priority < priority for index, priority in queue):
            queue.append((current_index, current_priority))
        else:
            order.append(current_index)
    print(order)
    return order.index(location) + 1