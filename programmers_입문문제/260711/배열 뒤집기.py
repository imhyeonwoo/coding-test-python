'''
정수가 들어 있는 배열 num_list가 매개변수로 주어집니다. 
num_list의 원소의 순서를 거꾸로 뒤집은 배열을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120821
'''
# 나의 풀이
def solution(num_list):
    answer = []
    for i in range(len(num_list)):
        answer.append(num_list[len(num_list) -(i+1)])
    return answer

# 개선 풀이
def solution(num_list):
    return num_list[::-1]