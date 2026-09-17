'''
valid 사용하는 아이디어 잊지 말자!
'''

def solution(park, routes):
    H = len(park)       # rows
    W = len(park[0])    # cols
    
    # 시작점 찾기
    for i in range(H):
        for j in range(W):
            if park[i][j] == "S":
                start = (i, j)
                break
    
    # 방향벡터 (dr, dc) -> N(-1,0) S(1,0) W(0,-1) E(0,1)
    vector = {
        'N': (-1, 0), 'S': (1, 0), 'W': (0, -1), 'E': (0, 1)
    }
    
    # 하나씩 살펴보기
    r, c = start  # 시작점
    
    for route in routes:
        op, n = route.split()   # 방향, 거리
        n = int(n)
        dr, dc = vector[op]
        
        temp_row, temp_col = r, c
        valid = True
        
        for i in range(n):
            temp_row += dr
            temp_col += dc
            if not (0 <= temp_row < H and 0 <= temp_col < W) or park[temp_row][temp_col] == 'X':
                valid = False
        
        if valid:
            r = temp_row
            c = temp_col
    
    return [r, c]