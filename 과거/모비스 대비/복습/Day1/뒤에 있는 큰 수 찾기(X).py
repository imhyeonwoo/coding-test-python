# 시간 초과 풀이
def solution(numbers):
    '''
    2 3 3 5
    (0,2) -> index 1~ 확인
             element가 2(num)보다 크면 answer[]에 append
             자기 뒤까지 다 확인해도 없으면 그때는 그냥 -1 append
             => for-else문
    '''
    answer = []
    
    for i, num in enumerate(numbers):
        for element in numbers[i+1:]:
            if element > num:
                answer.append(element)
                break
        else:
            answer.append(-1)
            
    return answer

# 개선 풀이
def solution(numbers):
    answer = [-1] * len(numbers)  # 뒷 큰수가 없으면 -1 유지
    
    stack = []  # 아직 뒷 큰수를 찾지 못한 원소의 인덱스 저장
    
    for i, num in enumerate(numbers):
        # 현재 값 num이 스택 top 원소보다 크다면 : 여기서 top은 아직 뒷 큰수를 찾지 못한 원소들 중 가장 최근 인덱스
        # num이 그 원소의 가장 가까운 뒷 큰수가 됨
        while stack and numbers[stack[-1]] < num:
            idx = stack.pop()
            answer[idx] = num
        
        # 현재 원소도 아직 자신의 뒷 큰수를 모르므로 스택에 저장
        stack.append(i)
    
    return answer