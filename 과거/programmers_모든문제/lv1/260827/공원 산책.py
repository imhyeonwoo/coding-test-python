'''
https://school.programmers.co.kr/learn/courses/30/lessons/172928
'''
# 틀린 나의 풀이 : 가는 길에 장애물 있는지 검사해야됨... 도착 지점이 장애물인지만 검사한게 잘못
def solution(park, routes):
    rows = len(park)    # 세로, h
    cols = len(park[0]) # 가로, w
    
    for i in range(cols):
        for j in range(rows):
            if park[j][i] == "S":
                s_row, s_col = j, i
    
    directions = {
        "N": (-1, 0),
        "S": (1, 0),
        "W": (0, -1),
        "E": (0, 1)
    }
    
    r, c = s_row, s_col
    
    for route in routes:
        direction, distance = route.split()
        distance = int(distance)
        d_row, d_col = directions[direction]
        d_row *= distance
        d_col *= distance
        
        if 0 <= r+d_row < rows and 0 <= c+d_col < cols:
            if park[r+d_row][c+d_col] == "X":
                continue
            else:
                r += d_row
                c += d_col
    print(r, c)

# 수정된 풀이
def solution(park, routes):
    rows = len(park)    # 세로, h
    cols = len(park[0]) # 가로, w
    
    for i in range(cols):
        for j in range(rows):
            if park[j][i] == "S":
                s_row, s_col = j, i
    
    directions = {
        "N": (-1, 0),
        "S": (1, 0),
        "W": (0, -1),
        "E": (0, 1)
    }
    
    r, c = s_row, s_col
    
    for route in routes:
        direction, distance = route.split()
        distance = int(distance)
        d_row, d_col = directions[direction]
        
        temp_r, temp_c = r, c
        valid = True
        
        for _ in range(distance):
            temp_r += d_row
            temp_c += d_col
            
            # 공원을 벗어나는 경우
            if not (0 <= temp_r < rows and 0 <= temp_c < cols):
                valid = False
                break
            # 이동 중 장애물을 만나는 경우
            if park[temp_r][temp_c] == "X":
                valid = False
                break
        
        if valid:
            r, c = temp_r, temp_c
    
    return [r, c]