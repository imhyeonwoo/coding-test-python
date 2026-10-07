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
                exit = (r, c)

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # BFS 탐색
    def bfs(start, target):
        sr, sc = start
        tr, tc = target

        # 여러번 지나갈 수 있으므로 bfs 내에서 visited 배열 선언
        visited = [[False] * cols for _ in range(rows)]

        queue = deque([(sr, sc)])
        visited[sr][sc] = True

        distance = [[0] * cols for _ in range(rows)]

        while queue:
            r, c = queue.popleft()

            if (r, c) == target:
                return distance[r][c]

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                # 경계
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                # 벽
                if maps[nr][nc] == 'X':
                    continue

                # 이미 방문
                if visited[nr][nc]:
                    continue

                # 여기까지 왔다면
                visited[nr][nc] = True
                distance[nr][nc] = distance[r][c] + 1
                queue.append((nr, nc))

        # 실패
        return False

    start_to_lever = bfs(start, lever)

    if not start_to_lever:
        return -1

    lever_to_exit = bfs(lever, exit)

    if not lever_to_exit:
        return -1

    return start_to_lever + lever_to_exit