'''
행렬의 덧셈은 행과 열의 크기가 같은 두 행렬의 같은 행, 같은 열의 값을 서로 더한 결과가 됩니다. 
2개의 행렬 arr1과 arr2를 입력받아, 행렬 덧셈의 결과를 반환하는 함수, solution을 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/12950
'''
# 틀리진 않은 나의 풀이
def solution(arr1, arr2):
    row = len(arr1)
    col = len(arr1[0])
    answer = [[0]*col for _ in range(row)]
    for i in range(row):
        for j in range(col):
            answer[i][j] = arr1[i][j] + arr2[i][j]
    return answer

# zip() 사용한 풀이
def solution(arr1, arr2):
    answer = []

    for row1, row2 in zip(arr1, arr2):
        row_sum = []

        for a, b in zip(row1, row2):
            row_sum.append(a + b)

        answer.append(row_sum)

    return answer

# 리스트 컴프리헨션까지 사용한 풀이
def solution(arr1, arr2):
    answer = []

    for row1, row2 in zip(arr1, arr2):
        answer.append([a + b for a, b in zip(row1, row2)])

    return answer

# 한 줄 풀이
def solution(arr1, arr2):
    return [
        [a + b for a, b in zip(row1, row2)]
        for row1, row2 in zip(arr1, arr2)
    ]