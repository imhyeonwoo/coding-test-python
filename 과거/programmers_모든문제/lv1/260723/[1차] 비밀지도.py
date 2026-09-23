'''
https://school.programmers.co.kr/learn/courses/30/lessons/17681
맞췄지만 더 파이썬스럽게 개선
'''
# 나의 코드
def int2bin(i, n):  # i를 길이 n의 이진수로 변환
    binary = []
    while i != 0:
        binary.append(i%2)
        i //= 2
    for j in range(n - len(binary)):
        binary.append(0)
    binary.reverse()
    return binary

def solution(n, arr1, arr2):
    map1 = [] * n
    map2 = [] * n
    final_map = [[0]*n for _ in range(n)]
    answer = [""] * n
    
    for i in arr1:
        map1.append(int2bin(i, n))
    for i in arr2:
        map2.append(int2bin(i, n))
    
    for i in range(n):
        for j in range(n):
            final_map[i][j] = map1[i][j] + map2[i][j]
            
    for i in range(n):
        for ch in final_map[i]:
            if ch == 0:
                answer[i] += " "
            else:
                answer[i] += "#"

    return answer

# 개선
def int2bin(number, n):
    binary = []

    while number != 0:
        binary.append(number % 2)
        number //= 2

    for _ in range(n - len(binary)):
        binary.append(0)

    binary.reverse()
    return binary


def solution(n, arr1, arr2):
    map1 = []
    map2 = []
    merged_map = [[0] * n for _ in range(n)]
    answer = [""] * n

    for number in arr1:
        map1.append(int2bin(number, n))

    for number in arr2:
        map2.append(int2bin(number, n))

    for i in range(n):
        for j in range(n):
            merged_map[i][j] = map1[i][j] + map2[i][j]

    for i in range(n):
        for cell in merged_map[i]:
            if cell == 0:
                answer[i] += " "
            else:
                answer[i] += "#"

    return answer