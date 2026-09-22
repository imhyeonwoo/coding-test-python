def solution(prices):
    N = len(prices)
    # answer = []
    
    # for i in range(N):
    #     answer.append((N-1) - i)
    answer = [(N-1-i) for i in range(N)]
    
    stack = []
    
    for i, price in enumerate(prices):
        while stack and prices[stack[-1]] > price:
            idx = stack.pop()
            answer[idx] = i - idx
        
        stack.append(i)
    
    return answer