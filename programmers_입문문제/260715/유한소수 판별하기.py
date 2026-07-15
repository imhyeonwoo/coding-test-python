'''
소수점 아래 숫자가 계속되지 않고 유한개인 소수를 유한소수라고 합니다. 
분수를 소수로 고칠 때 유한소수로 나타낼 수 있는 분수인지 판별하려고 합니다. 

유한소수가 되기 위한 분수의 조건은 다음과 같습니다.
- 기약분수로 나타내었을 때, 분모의 소인수가 2와 5만 존재해야 합니다.

두 정수 a와 b가 매개변수로 주어질 때, a/b가 유한소수이면 1을, 무한소수라면 2를 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120878
'''
# 틀린 나의 풀이 : 우연히 입출력 예시가 맞았을 뿐
def solution(a, b):
    '''
    1/1000 ~ 1까지 가능
    1000 * (a / b)
    1000 * (7/20) == 350
    1000 * (11/22) == 500
    1000 * (12/21) == 정수 아님
    '''
    print(1000*(a/b))
    print(round(1000*(a/b),0))
    return 1 if 1000*(a/b) == round(1000*(a/b), 0) else 2

'''
틀린 이유 : 문제에서 a, b가 최대 1000이라고 해서 소수점 아래 자릿수가 최대 3자리라는 뜻은 아님!!
- 반례) 1/16

round()로 유한소수를 판단하면 안 되는 이유 : 부동소수점 오차가 생길 수 있음
'''

# 수정 풀이
from math import gcd

def solution(a, b):
    prime_factors = []
    b //= gcd(a, b)
    
    for i in range(2, b+1):
        while b % i == 0:
            if i not in prime_factors:
                prime_factors.append(i)
            b //= i
    
    # print(prime_factors)
    # prime_factors에 2와 5 외의 숫자가 있는지 검사
    return 1 if set(prime_factors) <= {2, 5} else 2