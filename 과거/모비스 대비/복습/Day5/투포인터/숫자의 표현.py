# 엣지 케이스 점검!!
def solution(n):
    left = 1
    current = left
    answer = 0
    
    for right in range(2, n+1):
        current += right
        
        while current > n:
            current -= left
            left += 1
        
        if current == n:
            answer += 1
            
    return answer

# 수정 풀이
def solution(n):
    left = 0
    current = 0
    answer = 0
    
    for right in range(1, n+1):
        current += right
        
        while current > n:
            current -= left
            left += 1
        
        if current == n:
            answer += 1
            
    return answer
'''
right는 “오른쪽 끝 인덱스”가 아니라, 현재 연속 자연수 구간의 마지막 값
'''