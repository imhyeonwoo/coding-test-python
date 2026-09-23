# 틀린 나의 풀이 -> 시간초과
def solution(order):
    N = len(order)
    stack = []
    truck = []
    
    for i in range(1, N+1):
        turn = order[i-1]
        # print(truck)
        # print(stack)
        # print()
        
        if turn not in stack and turn not in truck:
            truck.append(turn)
            for j in range(1, turn):
                # if j not in stack:
                if j not in stack and j not in truck:
                    stack.append(j)
        else:
            if turn == stack[-1]:
                truck.append(turn)
                stack.pop()
            else:
                break
                
    return len(truck)


# 수정 풀이
def solution(order):
    N = len(order)
    
    current = 1     # 현재 메인 컨테이너에서 나오는 상자
    stack = []      # 보조 컨테이너
    truck = []      # 트럭에 넣은 상자
    
    for turn in order:
        while current < turn:
            stack.append(current)
            current += 1
            
        if current == turn:
            truck.append(current)
            current += 1
            
        else:
            if stack and stack[-1] == turn:
                truck.append(stack.pop())
            else:
                break
                
    return len(truck)