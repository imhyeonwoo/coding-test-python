'''
https://school.programmers.co.kr/learn/courses/30/lessons/12945
'''
# 나의 풀이
def solution(n):
    fibo = [0, 1]
    
    answer = 0
    for i in range(3, n+2):
        a = fibo[-2]
        b = fibo[-1]
        c = a + b
        fibo.append(c)
    
    return fibo[-1] % 1234567

# ============== 정석 풀이 ==============
# DP 배열 방식
def solution(n):
    fibo = [0, 1]

    for i in range(2, n + 1):
        fibo.append((fibo[i - 1] + fibo[i - 2]) % 1234567)

    return fibo[n]

# 공간 최적화 방식
def solution(n):
    a, b = 0, 1

    for _ in range(n):
        a, b = b, (a + b) % 1234567

    return a

'''
- 직전 두 값만 필요

초기
a = F(0) = 0
b = F(1) = 1

1회
a = 1
b = 1

2회
a = 1
b = 2

3회
a = 2
b = 3

- a와 b가 계속 한 칸씩 이동
'''

'''
피보나치 수가 엄청 빨리 커짐
% 한 번 하는 비용보다 거대한 정수를 계속 더하고 저장하는 비용이 더 문제가 될 수 있기 때문에 매번 % 1234567 하는게 좋음
- 물론 Python은 알아서 큰 수 처리하지만 C/C++은 그렇지 않음
'''