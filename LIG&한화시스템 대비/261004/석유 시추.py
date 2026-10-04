from collections import deque

def solution(land):
    
    rows = len(land)
    cols = len(land[0])
    
    visited = [[False] * cols for _ in range(rows)]
    
    vector = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def oil(graph, row, col):
        queue = deque([])
        oil_amount = 0
        touched_cols = set()
        
        queue.append((row, col))
        visited[row][col] = True
        oil_amount += 1
        touched_cols.add(col)
        
        while queue:
            r, c = queue.popleft()
            
            for dr, dc in vector:
                nr, nc = r + dr, c + dc

                if 0 <= nr < rows and 0 <= nc < cols and graph[nr][nc] == 1 and  not visited[nr][nc]:
                    visited[nr][nc] = True
                    oil_amount += 1
                    touched_cols.add(nc)
                    queue.append((nr, nc))

        return oil_amount, touched_cols
    
    possible_oils = [0] * cols
    
    for i in range(rows):
        for j in range(cols):
            if land[i][j] == 1 and not visited[i][j]:
                oil_amount, touched_cols = oil(land, i, j)
                
                for c in touched_cols:
                    possible_oils[c] += oil_amount
                    
    return max(possible_oils)