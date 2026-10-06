# 처음 나의 풀이
from collections import deque   # cost 1(constant) -> BFS

def solution(maps):
    rows = len(maps)
    cols = len(maps[0])

    # (START->LEVER) + (LEVER->EXIT)
    visited = [[False] * cols for _ in range(rows)]
    distance = [[0] * cols for _ in range(rows)]

    # START, LEVER, EXIT location(r,c)
    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'S':
                sr, sc = i, j
                break
    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'L':
                lr, lc = i, j
                break
    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'E':
                er, ec = i, j
                break

    # (dr, dc)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # BFS function
    def bfs(graph, start_row, start_col, target_row, target_col):
        queue = deque([])
        # start
        queue.append((start_row, start_col))
        visited[start_row][start_col] = True

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and 0 <= nc < cols) and maps[nr][nc] == 'O' and not visited[nr][nc]:
                    visited[nr][nc] = True
                    distance[nr][nc] = distance[r][c] + 1
                    queue.append((nr, nc))
                elif (nr == target_row and nc == target_col) and not visited[nr][nc]:
                    visited[nr][nc] = True
                    distance[nr][nc] = distance[r][c] + 1
                    break

    bfs(maps, sr, sc, lr, lc)

    if visited[lr][lc]:
        bfs(maps, lr, lc, er, ec)
    else:
        return -1

    return distance[er][ec]


# ================================================== 수정 풀이 ==================================================
from collections import deque

def solution(maps):
    rows = len(maps)
    cols = len(maps[0])

    distance = [[0] * cols for _ in range(rows)]

    # START, LEVER, EXIT
    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'S':
                sr, sc = i, j

    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'L':
                lr, lc = i, j

    for i in range(rows):
        for j in range(cols):
            if maps[i][j] == 'E':
                er, ec = i, j

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(start_row, start_col, target_row, target_col):
        visited = [[False] * cols for _ in range(rows)]

        queue = deque()
        queue.append((start_row, start_col))
        visited[start_row][start_col] = True

        while queue:
            r, c = queue.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # 범위
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                # 벽
                if maps[nr][nc] == 'X':
                    continue

                # 방문
                if visited[nr][nc]:
                    continue

                visited[nr][nc] = True
                distance[nr][nc] = distance[r][c] + 1

                # target 도착
                if nr == target_row and nc == target_col:
                    return True

                queue.append((nr, nc))

        return False

    # S -> L
    if not bfs(sr, sc, lr, lc):
        return -1

    # L -> E
    if not bfs(lr, lc, er, ec):
        return -1

    return distance[er][ec]


# ================================================== 정석 풀이 ==================================================
from collections import deque

def solution(maps):
    rows = len(maps)
    cols = len(maps[0])

    # S, L, E 위치 찾기
    for r in range(rows):
        for c in range(cols):
            if maps[r][c] == 'S':
                start = (r, c)
            elif maps[r][c] == 'L':
                lever = (r, c)
            elif maps[r][c] == 'E':
                exit_ = (r, c)

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(start, target):
        sr, sc = start
        tr, tc = target

        queue = deque([(sr, sc)])
        visited = [[False] * cols for _ in range(rows)]
        visited[sr][sc] = True

        distance = [[0] * cols for _ in range(rows)]

        while queue:
            r, c = queue.popleft()

            if (r, c) == (tr, tc):
                return distance[r][c]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                if maps[nr][nc] == 'X':
                    continue

                if visited[nr][nc]:
                    continue

                visited[nr][nc] = True
                distance[nr][nc] = distance[r][c] + 1
                queue.append((nr, nc))

        return -1

    # 시작 -> 레버
    start_to_lever = bfs(start, lever)

    if start_to_lever == -1:
        return -1

    # 레버 -> 출구
    lever_to_exit = bfs(lever, exit_)

    if lever_to_exit == -1:
        return -1

    return start_to_lever + lever_to_exit