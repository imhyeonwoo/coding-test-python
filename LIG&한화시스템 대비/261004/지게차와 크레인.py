from collections import deque

def solution(storage, requests):
    rows = len(storage)
    cols = len(storage[0])
    
    # storage를 빈칸으로 둘러싸주기
    rows += 2
    cols += 2
    maps = [['.'] * cols for _ in range(rows)]
    
    for i in range(1, rows-1):
        for j in range(1, cols-1):
            maps[i][j] = storage[i-1][j-1]
        
    # 빈칸 돌아다니면서 상하좌우에 target 있는지 보기
    # 빈칸 탐색 시작점은 maps의 (0,0)으로 고정
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def search_target(graph, sr, sc, target):
        queue = deque([])
        visited = [[False] * cols for _ in range(rows)]
        target_location = []
        
        queue.append((sr, sc))
        visited[sr][sc] = True
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                
                if visited[nr][nc]:
                    continue
                
                if graph[nr][nc] == '.':
                    visited[nr][nc] = True
                    queue.append((nr, nc))
                elif graph[nr][nc] == target:
                    visited[nr][nc] = True
                    target_location.append((nr, nc))
        
        return target_location
    
    for request in requests:
        target = request[0]
        
        # 크레인
        if len(request) == 2:
            for i in range(1, rows-1):
                for j in range(1, cols-1):
                    if maps[i][j] == target:
                        maps[i][j] = '.'
        
        else:
            target_location = search_target(maps, 0, 0, target)
            for r, c in target_location:
                maps[r][c] = '.'
                
        # for i in range(rows):
        #     print(maps[i])
        # print()
        
    cnt = 0
    
    for i in range(1, rows-1):
        for j in range(1, cols-1):
            if maps[i][j] != '.':
                cnt += 1
    
    return cnt