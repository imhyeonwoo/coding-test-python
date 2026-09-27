def solution(order):
    # 컨테이너 벨트 -> 1,2,3,... 순서 고정
    # 보조 컨테이너 -> 스택
    
    '''
    [4, 3, 1, 2, 5]

    1차례에 4가 필요
    → 메인에서 1,2,3을 stack에 넣음
    → 4를 트럭에 적재
    → current = 5, stack = [1,2,3]

    2차례에 3이 필요
    → stack top이 3이므로 트럭에 적재
    → current = 5 그대로, stack = [1,2]

    3차례에 1이 필요
    → stack top은 2
    → 1을 꺼낼 수 없으므로 종료

    정답 = 2
    '''
    
    current = 1
    stack = []      # 보조 컨테이너
    
    count = 0
    
    for turn in order:
        while current < turn:
            stack.append(current)
            current += 1
        
        if turn == current:
            count += 1
            current += 1
        
        elif stack and turn == stack[-1]:
            stack.pop()
            count += 1
            
        else:
            break
    
    return count