'''
자연수 n이 매개변수로 주어질 때 
n의 소인수를 오름차순으로 담은 배열을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120852
'''
# 답1
def solution(n):
    answer = []

    for i in range(2, n + 1):
        while n % i == 0:
            if i not in answer:
                answer.append(i)
            n //= i

    return answer

# 답2
def solution(n):
    answer = []

    for i in range(2, n + 1):
        if n % i == 0:
            answer.append(i)

        while n % i == 0:
            n //= i

    return answer

'''
# 소인수분해 패턴
if n % i == 0:
    answer.append(i)       # 소인수는 한 번만 기록

while n % i == 0:
    n //= i                # 같은 소인수는 전부 제거
'''