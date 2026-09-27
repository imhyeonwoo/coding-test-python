def solution(storage, requests):
    rows = len(storage)     # n
    cols = len(storage[0])  # m
    
    rows += 2
    cols += 2
    
    maps = [['.'] * (cols) for _ in range(rows)]
    
    for i in range(1, rows-1):
        for j in range(1, cols-1):
            maps[i][j] = storage[i-1][j-1]
    
    # for i in range(rows):
    #     print(maps[i])
    
    # 방향벡터 (dr, dc) 상하좌우
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    for request in requests:
        target = request[0]
        
        # 크레인
        if len(request) == 2:
            for i in range(1, rows-1):
                for j in range(1, cols-1):
                    if maps[i][j] == target:
                        maps[i][j] = '.'
        
        # 지게차
        else:
            visited = [[False]*cols for _ in range(rows)]
            stack = []
            start = (0, 0)
            stack.append(start)
            visited[0][0] = True
            
            remove = []
            
            while stack:
                r, c = stack.pop()
                
                for dr, dc in directions:
                    nr, nc = r + dr, c + dc
                    
                    # maps 밖에 위치하면 볼 필요 없음
                    if not (0 <= nr < rows and 0 <= nc < cols):
                        continue
                        
                    if visited[nr][nc]:
                        continue
                        
                    # 빈 공간이면 지게차가 이동 가능
                    if maps[nr][nc] == '.':
                        visited[nr][nc] = True
                        stack.append((nr, nc))
                        
                    # 요청한 컨테이너 만나면 제거 대상
                    elif maps[nr][nc] == target:
                        visited[nr][nc] = True
                        remove.append((nr, nc))
            
            for r, c in remove:
                maps[r][c] = '.'
    
    # for i in range(rows):
    #     print(maps[i])
    
    answer = 0
    
    for i in range(1, rows-1):
        for j in range(1, cols-1):
            if maps[i][j] != '.':
                answer += 1
    
    return answer