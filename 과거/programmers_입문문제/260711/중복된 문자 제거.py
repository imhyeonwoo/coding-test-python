'''
문자열 my_string이 매개변수로 주어집니다. 
my_string에서 중복된 문자를 제거하고 하나의 문자만 남긴 문자열을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120888
'''
# 틀린 기존 나의 풀이
def solution(my_string):
    my_string = list(my_string)
    # print(ord('a'), ord('z'), ord('A'), ord('Z'))
    for i in range(97, 123):
        my_string.remove(chr(i))
    for i in range(65, 91):
        my_string.remove(chr(i))
    return my_string

# - list.remove(x)에서 x가 없으면 오류
# - 중복된 문자 중 가장 앞에 있는 문자 하나만 남겨야 합니다.

# 수정 풀이
def solution(my_string):
    seen = []

    for ch in my_string:
        if ch not in seen:
            seen.append(ch)

    return ''.join(seen)

# 집합 사용
def solution(my_string):
    seen = set()
    answer = []

    for ch in my_string:
        if ch not in seen:
            seen.add(ch)
            answer.append(ch)

    return ''.join(answer)