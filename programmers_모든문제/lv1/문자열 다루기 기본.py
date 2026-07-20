'''
문자열 s의 길이가 4 혹은 6이고, 숫자로만 구성돼있는지 확인해주는 함수, solution을 완성하세요. 
예를 들어 s가 "a234"이면 False를 리턴하고 "1234"라면 True를 리턴하면 됩니다.
https://school.programmers.co.kr/learn/courses/30/lessons/12918
'''
def solution(s):
    if len(s) not in {4, 6}:
        return False
    else:
        for ch in s:
            if not ch.isdigit():
                return False
    return True

'''
여기서 얻어갈건
if len(s) not in {4, 6}:

if len(s) != 4 and len(s) != 6: 와 동일

드모르간 법칙 : == 조건들을 부정하면 or가 and로 바뀐다고 기억하면 됨
'''