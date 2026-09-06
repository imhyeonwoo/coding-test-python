'''
https://school.programmers.co.kr/learn/courses/30/lessons/154539
'''
# 시간 초과 풀이 + for-else문도 있음을 주의하자!! (꼭 if-else 아니여도 됨!)
def solution(numbers):
    answer = []
    for i, num in enumerate(numbers):
        '''
        numbers[i+1:] 중에 num보다 큰 수 있으면 끝
        '''
        for element in numbers[i+1:]:
            if element > num:
                answer.append(element)
                break
        else:
            answer.append(-1)
            
    # print(answer)
    return answer

# 수정 풀이 : Next Greater Element + Monotonic Stack(단조 스택)
'''
- 미리 -1 깔아놓고 시작
- 스택에 아직 뒷 큰수를 못 찾은 원소의 인덱스를 저장

- 현재 숫자가 등장했을 때
→ 이 숫자가 이전 숫자들의 뒷 큰수가 될 수 있는지 확인
'''
