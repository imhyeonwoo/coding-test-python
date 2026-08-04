'''
DFS 연습 문제 5 — 미로에서 도착 가능 여부

1은 이동 가능한 길, 0은 벽이다.
시작점 (0, 0)에서 출발해서 상하좌우로 이동할 때, 도착점 (row - 1, col - 1)에 도달할 수 있는지 구해라.
도달할 수 있으면 True, 없으면 False를 출력해.

maze = [
    [1, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]

출력:True
'''
maze = [
    [1, 1, 0, 0],
    [0, 1, 1, 0],
    [0, 0, 1, 1],
    [0, 0, 0, 1]
]

row = len(maze)
col = len(maze[0])

visited = [[False] * col for _ in range(row)]

def dfs(maze, point, visited):
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
    ]
    x, y = point
    visited[x][y] = True

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy
        if 0 <= nx < row and 0 <= ny < col:
            if maze[nx][ny] == 1 and not visited[nx][ny]:
                dfs(maze, (nx, ny), visited)

dfs(maze, (0, 0), visited)

# if visited[row-1][col-1]:
#     print("True")
# else:
#     print("False")
print(visited[row-1][col-1])


# ===================== 문제 의도 =====================
directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1)
]

def dfs(maze, point, visited):
    x, y = point

    if x == row - 1 and y == col - 1:
        return True

    visited[x][y] = True

    for dx, dy in directions:
        nx = x + dx
        ny = y + dy

        if 0 <= nx < row and 0 <= ny < col:
            if maze[nx][ny] == 1 and not visited[nx][ny]:
                if dfs(maze, (nx, ny), visited):
                    return True

    return False