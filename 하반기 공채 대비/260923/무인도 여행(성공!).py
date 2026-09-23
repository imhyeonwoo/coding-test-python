def solution(maps):
    rows = len(maps)
    cols = len(maps[0])
    
    # Graph Representation
    network = [[0]*cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'X':
                network[i][j] = 0
            else:
                network[i][j] = int(maps[i][j])
                
    visited = [[False] * cols for _ in range(rows)]
    
    # 방향 벡터 (dr, dc) => 상(-1, 0), 하(1, 0), 좌(0, -1), 우(0, 1)
    vector = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def connected(graph, start):
        day = 0
        stack = []
        stack.append(start)
        
        row, col = start
        visited[row][col] = True
        day += graph[row][col]
        
        # 상하좌우 살펴보면서 갈 수 있는 곳 다 가기
        while stack:
            r, c = stack.pop()
            for i in range(4):
                dr, dc = vector[i]
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols) and graph[nr][nc] != 0 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    day += graph[nr][nc]
                    stack.append((nr, nc))
                    
        return day
                   
    answer = []
    
    for i in range(rows):
        for j in range(cols):
            if network[i][j] != 0 and not visited[i][j]:
                # print((i,j), connected(network, (i, j)))
                answer.append(connected(network, (i, j)))
    
    if answer:
        return sorted(answer)
    else:
        return [-1]