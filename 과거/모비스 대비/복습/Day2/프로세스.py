from collections import deque

def solution(priorities, location):
    '''
    location은 초기 인덱스이므로 계속 인덱스 가지고 있어야 함
    '''
    queue = deque(enumerate(priorities))
    # print(priorities)
    
    order = []
    
    while queue:
        current_idx, current_pr = queue.popleft()
        
        if any(current_pr < pr for idx, pr in queue):
            queue.append((current_idx, current_pr))
        
        else:
            order.append(current_idx)
            
    # print(order)
    # print(order.index(location))
    
    return order.index(location) + 1