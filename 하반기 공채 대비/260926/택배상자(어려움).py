def solution(order):
    current = 1     # 현재 컨테이너 벨트에서 나오는 상자
    stack = []      # 보저 컨테이너 벨트
    count = 0
    
    for target in order:
        
        while current < target:
            stack.append(current)
            current += 1
            
        if current == target:
            count += 1
            current += 1
        
        elif stack and stack[-1] == target:
            count += 1
            stack.pop()
            
        else:
            break
        
    return count