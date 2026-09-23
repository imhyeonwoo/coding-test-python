def solution(park, routes):
    rows = len(park)    # H
    cols = len(park[0]) # W

    # 시작점(s_row, s_col) 찾기
    for i in range(rows):
        for j in range(cols):
            if park[i][j] == 'S':
                s_row, s_col = i, j
                break
    
    # 방향 벡터 (dr, dc)
    vector = {
        'N': (-1, 0),    # 상(North)
        'S': (1, 0),     # 하(South)
        'W': (0, -1),    # 좌(West)
        'E': (0, 1)      # 우(East)
    }
    
    current_row, current_col = s_row, s_col
    
    for route in routes:
        direction, distance = route.split()
        dr, dc = vector[direction]
        distance = int(distance)
        
        temp_row, temp_col = current_row, current_col
        valid = True
        
        for i in range(distance):
            temp_row += dr
            temp_col += dc
            if not (0 <= temp_row < rows and 0 <= temp_col < cols) or park[temp_row][temp_col] == 'X':
                valid = False
                break
        
        # 위의 과정을 다 통과했다면 진짜 row, col 옮기기
        if valid:
            current_row, current_col = temp_row, temp_col
    
    return [current_row, current_col]