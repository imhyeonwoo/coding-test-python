'''
DFS 연습 문제 4 — 섬의 개수

1은 땅, 0은 바다를 뜻하는 2차원 배열이 주어진다.
상하좌우로 붙어 있는 땅들은 하나의 섬으로 본다.
섬의 개수를 구해라.

grid = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 1, 1],
    [0, 1, 0, 0, 0]
]

반환값:3
'''
grid = [
    [1, 1, 0, 0, 0],
    [1, 1, 0, 1, 1],
    [0, 0, 0, 1, 1],
    [0, 1, 0, 0, 0]
]

row = len(grid)
col = len(grid[0])

visited = [[False] * col for _ in range(row)]
# print(visited)

def dfs(graph, current, visited):
    x, y = current
    visited[x][y] = True

    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
    ]

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < row and 0 <= ny < col:
            # if graph[nx][ny] == 1:            # 방문 여부도 검사해야 함
            if graph[nx][ny] == 1 and not visited[nx][ny]:
                next = (nx, ny)
                dfs(graph, next, visited)

answer = 0
for i in range(row):
    for j in range(col):
        # if not visited[i][j]:                 # 섬만 세야함
        if grid[i][j] == 1 and not visited[i][j]:
            dfs(grid, (i, j), visited)
            answer += 1

print(answer)