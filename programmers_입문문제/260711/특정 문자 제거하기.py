'''
문자열 my_string과 문자 letter이 매개변수로 주어집니다. 
my_string에서 letter를 제거한 문자열을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120826
'''
# 나의 풀이
def solution(my_string, letter):
    # print(list(my_string))
    my_string = list(my_string)
    # print(my_string)
    remove_set = {letter}
    return ''.join(ch for ch in my_string if ch not in remove_set)

# 개선
# letter는 문자 하나뿐이라 set까지 만들 필요가 없다
def solution(my_string, letter):
    return ''.joint(ch for ch in my_string if ch != letter)