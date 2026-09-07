def solution(ingredient):
    hamburger = [1, 2, 3, 1]
    answer = 0
    stack = []
    
    for element in ingredient:
        stack.append(element)
        
        if len(stack) >= 4 and stack[-4:] == hamburger:
            answer += 1
            del stack[-4:]
    
    return answer


# 
def solution(ingredient):
    hamburger = [1, 2, 3, 1]
    answer = 0
    stack = []

    for element in ingredient:
        stack.append(element)

        if len(stack) >= 4 and stack[-4:] == hamburger:
            answer += 1
            del stack[-4:]

    return answer