# BFS에서 다음 방문 노드 -> 확인할 것 : 이미 방문 여부도!!
# 틀린 풀이
from collections import deque

def solution(maps):
    n = len(maps)       # rows
    m = len(maps[0])    # cols
    
    start = (0, 0)      # 시작 인덱스
    goal = (n-1, m-1)   # 목표 인덱스
    
    visited = [[False] * m for _ in range(n)]
    distance = [[0] * m for _ in range(n)]
    
    queue = deque([])
    
    # 시작점 처리
    queue.append(start)
    visited[0][0] = True
    distance[0][0] = True
    
    # 방향 벡터 (dr,dc) : 상(-1,0), 하(1,0), 좌(0,-1), 우(0,1)
    direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        row, col = queue.popleft()
        
        # 상하좌우 갈 수 있는지 보기
        for i in range(4):
            next_row = row + direction[i][0]
            next_col = col + direction[i][1]
            
            if 0 <= next_row < n and 0 <= next_col < m: # 일단 maps 안에?
                if maps[next_row][next_col] == 1:    # 갈 수 있다면
                    visited[next_row][next_col] = True  # 방문처리
                    distance[next_row][next_col] = distance[row][col] + 1
                    queue.append((next_row, next_col))
                    


# 수정 풀이
from collections import deque

def solution(maps):
    n = len(maps)       # rows
    m = len(maps[0])    # cols
    
    start = (0, 0)      # 시작 인덱스
    # goal = (n-1, m-1)   # 목표 인덱스
    
    visited = [[False] * m for _ in range(n)]
    distance = [[0] * m for _ in range(n)]
    
    queue = deque([])
    
    # 시작점 처리
    queue.append(start)
    visited[0][0] = True
    distance[0][0] = 1      # True 아님 -> 주의!!
    
    # 방향 벡터 (dr,dc) : 상(-1,0), 하(1,0), 좌(0,-1), 우(0,1)
    direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while queue:
        row, col = queue.popleft()
        
        # 상하좌우 갈 수 있는지 보기
        for i in range(4):
            next_row = row + direction[i][0]
            next_col = col + direction[i][1]
            
            if 0 <= next_row < n and 0 <= next_col < m: # 일단 maps 안에?
                if maps[next_row][next_col] == 1 and not visited[next_row][next_col]:    # 갈 수 있다면
                    visited[next_row][next_col] = True  # 방문처리
                    distance[next_row][next_col] = distance[row][col] + 1
                    queue.append((next_row, next_col))
    
    # for i in range(n):
    #     print(visited[i])
    # print()
    # for i in range(n):
    #     print(distance[i])
        
    return distance[n-1][m-1] if visited[n-1][m-1] else -1