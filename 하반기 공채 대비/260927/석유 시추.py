# 맞췄지만 효율성 테스트 통과 못함
from collections import deque

def solution(land):
    
    rows = len(land)    # n
    cols = len(land[0]) # m
    
    # 상하좌우 방향 벡터 (dr, dc)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # 시작점(석유있는곳에서 할 예정)과 연결된 모든 석유량 구하기
    def oil(graph, start_row, start_col):
        queue = deque([])
        amount = 1
        
        queue.append((start_row, start_col))
        visited[start_row][start_col] = True
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if 0 <= nr < rows and 0 <= nc < cols and graph[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    amount += 1
                    queue.append((nr, nc))
        
        return amount
        
    # column 중에 택 1
    oils = []
    
    for col in range(cols):
        temp = 0
        visited = [[False] * cols for _ in range(rows)]
        for row in range(rows):
            if land[row][col] == 1 and not visited[row][col]: # 파다 보니 석유 만남
                temp += oil(land, row, col)
        oils.append(temp)
    
    # print(oils)
    
    return max(oils)


# =============================================== 수정 풀이 ===============================================
from collections import deque

def solution(land):
    
    rows = len(land)    # n
    cols = len(land[0]) # m
    
    visited = [[False] * cols for _ in range(rows)]
    
    # 상하좌우 방향 벡터 (dr, dc)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    # 시작점(석유있는곳에서 할 예정)과 연결된 모든 석유량 구하기 + 그 석유덩어리가 걸치고 있는 column 집합도 함께 구하기
    def oil(graph, start_row, start_col):
        queue = deque([])
        amount = 1
        
        queue.append((start_row, start_col))
        visited[start_row][start_col] = True
        
        # 석유 덩어리가 걸치고 있는 column
        touched_cols = set()
        touched_cols.add(start_col)
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                
                if 0 <= nr < rows and 0 <= nc < cols and graph[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    amount += 1
                    touched_cols.add(nc)
                    queue.append((nr, nc))
        
        return amount, touched_cols
        
    # 각 열에서 얻을 수 있는 총 석유량
    oils = [0] * cols   # 
    
    for row in range(rows):
        for col in range(cols):
            if land[row][col] == 1 and not visited[row][col]:
                amount, touched_cols = oil(land, row, col)
                
                # print(amount, touched_cols)
                
                for c in touched_cols:
                    oils[c] += amount
    
    return max(oils)