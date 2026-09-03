'''
https://school.programmers.co.kr/learn/courses/30/lessons/12949
'''
# 풀이
def solution(arr1, arr2):
    '''
    1 4        3 3 3
    3 2        3 3 3
    4 1
    
    3,2,2,3
    2,1,1,2
    
    [0][0]*[0][0]+[0][1]*[1][0], [0][0]*[1][0]+[0][1]*[1][1], [0][0]*[2][0]+[0][1]*[2][1]
    arr1[1][0]
    arr2[row1][0]
    
    결과물 : row1 x col2
    '''
    row1, col1 = len(arr1), len(arr1[0])
    row2, col2 = len(arr2), len(arr2[0])
    answer = [[0]*col2 for _ in range(row1)]
    
    # print(row1, col1, row2, col2)
    
    for i in range(row1):
        for j in range(col2):
            for k in range(col1):
                answer[i][j] += arr1[i][k]*arr2[k][j]
                
    return answer


'''
# 행렬곱
# A: m x n
# B: n x p
# 결과: m x p

for i in range(m):
    for j in range(p):
        for k in range(n):
            answer[i][j] += A[i][k] * B[k][j]
'''