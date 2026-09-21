from collections import deque

def solution(priorities, location):
    queue = deque(list(enumerate(priorities)))
    
    orders = []
    
    while queue:
        current_process, current_priority = queue.popleft()
        if any(current_priority < priority for _, priority in queue):
            queue.append((current_process, current_priority))
        else:
            orders.append(current_process)
        
    # print(orders)
    return orders.index(location) + 1