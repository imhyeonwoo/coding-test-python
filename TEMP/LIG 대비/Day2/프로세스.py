from collections import deque

def solution(priorities, location):
    queue = deque()
    
    for i, priority in enumerate(priorities):
        queue.append((i, priority))
        
    order = []
    j = 0
    
    while queue:
        current_idx, current_pr = queue.popleft()
        
        if any(current_pr < priority for idx, priority in queue):
            queue.append((current_idx, current_pr))
        else:
            order.append((current_idx, current_pr))
            j += 1
            if current_idx == location:
                return j
                # print(j)
    
    # print(order)
    