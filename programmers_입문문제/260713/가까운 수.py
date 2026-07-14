'''
정수 배열 array와 정수 n이 매개변수로 주어질 때, 
array에 들어있는 정수 중 n과 가장 가까운 수를 return 하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120890
'''
# 절반 정도만 낮은 나의 기존 풀이
def solution(array, n):
    abs_array = [abs(i - n) for i in sorted(array)]
    return array[abs_array.index(min(abs_array))]
''' 
정렬 자체는 맞는 방향. 다만 array와 abs_array의 순서가 반드시 서로 맞아야 함. 
그렇다고 abs_array = [abs(i - n) for i in array.sort()]하면 안됨.
    - 왜냐하면 정렬된 리스트를 반환하지 않고 None을 반환 -> 즉, abs(i - n) for i in None 이 되어버림
'''

# 개선된 풀이
def solution(array, n):
    # array = sorted(array)
    array.sort()
    abs_array = [abs(i - n) for i in array]
    return array[abs_array.index(min(abs_array))]