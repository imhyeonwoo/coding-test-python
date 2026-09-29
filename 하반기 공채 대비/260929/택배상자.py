def solution(order):
    # 컨테이너 벨트 : 1,2,3,... 순서
    # 보조 컨테이너 벨트 : LIFO -> stack
    current = 1
    stack = []
    cnt = 0
    
    for turn in order:
        while current < turn:
            stack.append(current)
            current += 1
        
        if current == turn:
            cnt += 1
            current += 1
            
        elif stack and stack[-1] == turn:
            stack.pop()
            cnt += 1
        
        else:
            break
    
    return cnt