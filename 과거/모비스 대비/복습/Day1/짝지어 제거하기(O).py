def solution(s):
    '''
    [b]
    a -> b!=a -> [b,a]
    a -> a==a -> [b]
    b -> b==b -> []
    a ->      -> [a]
    a -> a==a -> []
    
    [c]
    d -> d!=c -> [c,d]
    c -> d!=c -> [c,d,c]
    d -> c!=d -> [c,d,c,d]    
    '''
    stack = [s[0]]
    
    for i in range(1, len(s)):
        if stack and s[i] == stack[-1]:
            stack.pop()
        else:
            stack.append(s[i])
            
    return 0 if stack else 1

# 조금 단순화한 버전
def solution(s):
    stack = []

    for current in s:
        if stack and current == stack[-1]:
            stack.pop()
        else:
            stack.append(current)

    return 0 if stack else 1