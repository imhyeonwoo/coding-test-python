# 88.5 / 100
def solution(new_id):
    
    specials = "-_.~!@#$%^&*()=+[{]}:?,<>/"
    not_allowed = "~!@#$%^&*()=+[{]}:?,<>/"
    
    capitals = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    result = []
    
    for i in range(len(new_id)):
        current = new_id[i]
        
        # 1단계
        if current in capitals:
            result.append(current.lower())
        # 2단계
        elif current in not_allowed:
            continue
        # 3단계
        elif current == '.' and i > 0 and new_id[i-1] == '.':
            continue
        # 4단계 일부
        elif current == '.' and not result:
            continue
        
        else:
            result.append(current)
            
        if len(result) >= 15:
            break

    # 4단계 나머지 일부
    while result and result[-1] == '.':
        result.pop()
    
    # 5단계
    if not result:
        result.append('a')
    
    last = result[-1]
    while len(result) < 3:
        result.append(last)
    
    return ''.join(result)


# 수정 풀이 -> 3단계에서 잘못
def solution(new_id):
    
    specials = "-_.~!@#$%^&*()=+[{]}:?,<>/"
    not_allowed = "~!@#$%^&*()=+[{]}:?,<>/"
    
    capitals = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    result = []
    
    for i in range(len(new_id)):
        current = new_id[i]
        
        # 1단계
        if current in capitals:
            result.append(current.lower())
        # 2단계
        elif current in not_allowed:
            continue
        # 3단계
        elif current == '.' and result and result[-1] == '.':
            continue
        # 4단계 일부
        elif current == '.' and not result:
            continue
        else:
            result.append(current)
            
        if len(result) >= 15:
            break

    # 4단계 나머지 일부
    while result and result[-1] == '.':
        result.pop()
    
    # 5단계
    if not result:
        result.append('a')
    
    last = result[-1]
    while len(result) < 3:
        result.append(last)
    
    return ''.join(result)