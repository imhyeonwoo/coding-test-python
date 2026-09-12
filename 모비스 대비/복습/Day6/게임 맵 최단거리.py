# 풀이 1
from collections import deque

def solution(maps):
    rows = len(maps)
    cols = len(maps[0])
    
    queue = deque()
    visited = [[False] * cols for _ in range(rows)]
    distance = [[0] * cols for _ in range(rows)]
    
    # starting point
    queue.append((0, 0))
    visited[0][0] = True
    distance[0][0] = 1
    
    # (r,c) => 상(-1,0) 하(1,0) 좌(0,-1) 우(0,1)
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    
    while queue:
        r, c = queue.popleft()
        
        for i in range(4):
            nr = r + dr[i]
            nc = c + dc[i]
            
            if 0 <= nr < rows and 0 <= nc < cols:
                if maps[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    distance[nr][nc] = distance[r][c] + 1
                    queue.append((nr, nc))
    
    # for i in range(rows):
    #     print(visited[i])
    # print()
    # for i in range(rows):
    #     print(distance[i])
    
#   [True, False, True, True, True]
#   [True, False, True, False, True]
#   [True, False, True, True, True]
#   [True, True, True, False, True]
#   [False, False, False, False, True]

#   [1, 0, 9, 10, 11]
#   [2, 0, 8, 0, 10]
#   [3, 0, 7, 8, 9]
#   [4, 5, 6, 0, 10]
#   [0, 0, 0, 0, 11]
    
    return distance[rows-1][cols-1] if visited[rows-1][cols-1] else -1

# 풀이 2
from collections import deque

def solution(maps):
    rows = len(maps)
    cols = len(maps[0])
    
    queue = deque()
    
    # starting point
    queue.append((0, 0))
    
    dr = [-1, 1, 0, 0]
    dc = [0, 0, -1, 1]
    
    while queue:
        r, c = queue.popleft()
        
        # 상하좌우 살펴보면서 갈 수 있는 곳 queue에 넣기
        for i in range(4):
            nr = r + dr[i]
            nc = c + dc[i]
            
            # 유효성 검사
            if 0 <= nr < rows and 0 <= nc < cols:
                    # 아직 안 방문 안했는가? -> 1일 때
                    if maps[nr][nc] == 1:
                        maps[nr][nc] = maps[r][c] + 1   # 방문 처리
                        queue.append((nr, nc))
                        
    # 목표에 도달했다면 maps[rows-1][cols-1]는 1이면 안됨
    if maps[rows-1][cols-1] == 1:
        return -1
    
    return maps[rows-1][cols-1]