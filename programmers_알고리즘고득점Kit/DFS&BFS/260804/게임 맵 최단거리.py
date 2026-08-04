'''
https://school.programmers.co.kr/learn/courses/30/lessons/1844
'''
# 풀이
from collections import deque

def solution(maps):
    n = len(maps)       # 행의 개수
    m = len(maps[0])    # 열의 개수
    
    def bfs(maps):
        distance = [[0] * m for _ in range(n)]
        distance[0][0] = 1
        
        queue = deque([(0, 0)])
        
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
        
        while queue:
            row, col = queue.popleft()
            
            for drow, dcol in directions:
                next_row = row + drow
                next_col = col + dcol
                
                # map 밖으로 나갈 경우
                if next_row < 0 or next_row >= n or next_col < 0 or next_col >= m:
                    continue
                
                # map의 벽일 경우
                if maps[next_row][next_col] == 0:
                    continue
                
                # 이미 방문한 경우
                if distance[next_row][next_col] != 0:
                    continue
                    
                distance[next_row][next_col] = distance[row][col] + 1
                queue.append((next_row, next_col))
        
        answer = distance[n-1][m-1]
        return answer if answer > 0 else -1
    
    return bfs(maps)