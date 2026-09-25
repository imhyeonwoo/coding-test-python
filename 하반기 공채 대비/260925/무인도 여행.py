def solution(maps):
    # maps = ["X591X","X1X5X","X231X", "1XXX1"]
    
    rows = len(maps)
    cols = len(maps[0])

    visited = [[False] * cols for _ in range(rows)]
    
    # 방향 벡터 (dr, dc) => 상 하 좌 우
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def connected_islands(graph, start):
        row, col = start
        
        stack = []
        total_day = 0
        
        # 시작노드 처리
        stack.append(start)
        visited[row][col] = True
        total_day += int(graph[row][col])   # 어차피 connected_islands 계산은 섬에서만 할거라
        
        while stack:
            r, c = stack.pop()  # row, col
            
            # 상하좌우 살펴보고 미방문 "섬"이면 이어버리기
            for i in range(4):
                dr, dc = directions[i]
                nr, nc = r + dr, c + dc
                
                # row, col 범위 내 + isdigit + not visited
                if 0 <= nr < rows and 0 <= nc < cols and graph[nr][nc].isdigit() and not visited[nr][nc]:
                    visited[nr][nc] = True
                    total_day += int(graph[nr][nc])
                    stack.append((nr, nc))
        
        return total_day
    
    # print(connected_islands(maps, (0,1)))
    
    dates = []
    
    for i in range(rows):
        for j in range(cols):
            if maps[i][j].isdigit() and not visited[i][j]:
                # print((i,j), connected_islands(maps, (i, j)))
                dates.append(connected_islands(maps, (i, j)))
    
    if dates:
        return sorted(dates)
    
    return [-1]