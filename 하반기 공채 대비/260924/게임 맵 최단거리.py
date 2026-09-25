from collections import deque

def solution(maps):
    # 지나가야하는 "칸의 개수"
    
    rows = len(maps)
    cols = len(maps[0])
    
    queue = deque([])
    visited = [[False] * cols for _ in range(rows)]
    distance = [[0] * cols for _ in range(rows)]
    
    # 시작 노드 처리
    start = (0, 0)
    queue.append(start)
    visited[0][0] = True
    distance[0][0] = 1      # 칸의 개수라 0이 아닌 1
    
    # 방향 벡터 (dr, dc)
    direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        row, col = queue.popleft()
        
        # 상하좌우 살펴보고 maps 안이고, 벽 아니고, 방문 안한 길이면 queue에 넣기
        for i in range(4):
            dr, dc = direction[i]
            nr, nc = row+dr, col+dc     # next row & col
            
            if 0 <= nr < rows and 0 <= nc < cols and maps[nr][nc] == 1 and not visited[nr][nc]:
                visited[nr][nc] = True
                distance[nr][nc] = distance[row][col] + 1
                queue.append((nr, nc))
    
#     for i in range(rows):
#         print(visited[i])
    
#     print()
    
#     for i in range(rows):
#         print(distance[i])

    if visited[rows-1][cols-1]:
        return distance[rows-1][cols-1]
    
    return -1