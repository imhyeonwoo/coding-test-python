def solution(numbers):
    N = len(numbers)
    answer = [-1] * N
    
    stack = []  # 아직 뒷 큰 수 못 찾은 인덱스
    
    for i, num in enumerate(numbers):
        # stack의 top에 해당하는 값이 num보다 작으면 그 값의 뒷큰수는 num
        while stack and numbers[stack[-1]] < num:
            idx = stack.pop()
            answer[idx] = num
        
        # 뒷큰수 못 찾은 인덱스
        stack.append(i)
    
    return answer