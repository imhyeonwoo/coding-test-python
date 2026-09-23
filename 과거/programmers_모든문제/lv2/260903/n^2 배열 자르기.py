'''

'''
# 초기 시간 초과난 풀이
def solution(n, left, right):
    temp = [[0]*n for _ in range(n)]
    
    for i in range(n):
        for j in range(i+1):
            for k in range(i+1):
                if temp[j][k] == 0:
                    temp[j][k] = i+1
    
    arr = []
    
    for i in range(n):
        for j in range(n):
            arr.append(temp[i][j])
    
    return arr[left:right+1]

# 규칙을 찾자!
def solution(n, left, right):
    '''
    n = 4
    1 2 3 4
    2 2 3 4
    3 3 3 4
    4 4 4 4
    
    00 -> 1
    01 -> 2
    02 -> 3
    03 -> 4
    
    10 -> 2
    11 -> 2
    12 -> 3
    13 -> 4
    
    ...
    
    각 칸의 값 : max[row][col] + 1
    '''
    
    '''
    left, right의 1차원 index가 2차원 배열에서의 row, col 값은?
    idx=7 -> 8번째 -> [1][3]
    1==7//4, 3==7%4
    row = idx//n
    col = idx%n
    '''
    arr = []
    
    for idx in range(left, right+1):
        row = idx//n
        col = idx%n
        
        arr.append(max(row, col) + 1)
    
    return arr