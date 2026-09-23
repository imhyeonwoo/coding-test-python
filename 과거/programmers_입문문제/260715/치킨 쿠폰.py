'''
프로그래머스 치킨은 치킨을 시켜먹으면 한 마리당 쿠폰을 한 장 발급합니다. 
쿠폰을 열 장 모으면 치킨을 한 마리 서비스로 받을 수 있고, 서비스 치킨에도 쿠폰이 발급됩니다. 
시켜먹은 치킨의 수 chicken이 매개변수로 주어질 때 받을 수 있는 최대 서비스 치킨의 수를 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120884
'''
# 나의 답변
def solution(chicken):
    answer = 0
    a = chicken // 10
    b = chicken % 10
    while True:
        # print(a, b)
        answer += a
        if a+b < 10:
            break
        coupon = a + b
        a = coupon // 10
        b = coupon % 10
    return answer
'''
1081 // 10 == 108   a
1081 % 10 == 1      b

(108+1) // 10 == 10 (a+b)
(108+1) % 10 == 9   

(10+9) // 10 == 1
(10+9) % 10 == 9

(1+9) // 10 == 1
(1+9) % 10 == 0

(1+0) // 10 == 1 < 10 : break
(1 + 0) % 10 == 1

=> 108 + 10 + 1 + 1 = 120
'''