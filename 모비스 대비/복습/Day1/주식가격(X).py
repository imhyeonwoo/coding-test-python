# 풀이 1
def solution(prices):
    n = len(prices)
    answer = [0] * n
    
    stack = []      # 아직 가격 하락 시점을 찾지 못한 인덱스
    
    for i, price in enumerate(prices):
        while stack and prices[stack[-1]] > price:
            idx = stack.pop()
            answer[idx] = i - idx
        
        stack.append(i)
        
    # 끝까지 가격이 떨어지지 않는 경우
    while stack:
        idx = stack.pop()
        answer[idx] = n - 1 - idx
        
    return answer

