'''
3x 마을 사람들은 3을 저주의 숫자라고 생각하기 때문에 3의 배수와 숫자 3을 사용하지 않습니다. 
3x 마을 사람들의 숫자는 다음과 같습니다.

10진법	3x 마을에서 쓰는 숫자	10진법	3x 마을에서 쓰는 숫자
1	            1	            6	        8
2	            2	            7	        10
3	            4	            8	        11
4	            5	            9	        14
5	            7	            10	        16

정수 n이 매개변수로 주어질 때, n을 3x 마을에서 사용하는 숫자로 바꿔 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120871
'''
# 틀린 나의 풀이 : 런타임 에러
def solution(n):
    numbers = [i for i in range(1, 146) if i % 3 != 0 and "3" not in str(i)]
    return numbers[n-1]

# 수정 풀이
def solution(n):
    numbers = []
    i = 1
    # while len(numbers) <= 100:    # numbers의 길이가 100인 상태에서도 한 번 더 반복
    # while len(numbers) < 100:     # 입력받은 n만큼만 구하면 되므로
    while len(numbers) < n:
        if i % 3 != 0 and "3" not in str(i):
            numbers.append(i)
        i += 1
    return numbers[n-1]