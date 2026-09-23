# 틀린 나의 풀이
def solution(park, routes):
    W = len(park)
    H = len(park[0])
    
    dir_dict = {    # (dr,dc) => E:(0,1), W:(0,-1), S:(1,0), N:(-1,0)
        "E": (0, 1),
        "W": (0, -1),
        "S": (1, 0),
        "N": (-1, 0)
    }
    
    # starting point
    # row, col = 0, 0
    for i in range(W):
        for j in range(H):
            if park[i][j] == "S":
                row, col = i, j
                break
    
    for route in routes:
        direction, distance = route.split()
        distance = int(distance)
        dr, dc = dir_dict[direction]
        
        # row, col 한 칸 씩 움직여보면서 가능 여부 판단하기
        for i in range(distance):
            temp_r = row + dr
            temp_c = col + dc
            # map 안에 있는가?
            if 0 <= nr < W and 0 <= nc < H:
                # 장애물 만남?
                if park[nr][nc] == "X":
                    break
            # map 안에 없으면 볼 필요도 없이 해당 route 종료
            else:
                break
                
            # 위에 두 개 다 통과했으면 이동
            row = nr
            col = nc
    
    return [row, col]

# 수정 풀이
def solution(park, routes):
    W = len(park)
    H = len(park[0])
    
    dir_dict = {
        "E": (0, 1),
        "W": (0, -1),
        "S": (1, 0),
        "N": (-1, 0)
    }
    
    # starting point
    for i in range(W):
        for j in range(H):
            if park[i][j] == "S":
                row, col = i, j
                break
    
    for route in routes:
        direction, distance = route.split()
        distance = int(distance)
        dr, dc = dir_dict[direction]
        
        # 실제 위치가 아니라 임시 위치로 먼저 움직여보기
        temp_row = row
        temp_col = col
        possible = True
        
        for i in range(distance):
            nr = temp_row + dr
            nc = temp_col + dc
            
            # map 밖
            if not (0 <= nr < W and 0 <= nc < H):
                possible = False
                break
            
            # 장애물
            if park[nr][nc] == "X":
                possible = False
                break
            
            # 임시 위치만 이동
            temp_row = nr
            temp_col = nc
        
        # 모든 칸을 문제없이 이동했을 때만 실제 위치 변경
        if possible:
            row = temp_row
            col = temp_col
    
    return [row, col]