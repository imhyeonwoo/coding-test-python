def solution(maps):
    rows = len(maps)
    cols = len(maps[0])

    visited = [[False] * cols for _ in range(rows)]

    # direction vectors : (dr, dc)
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # Count connected days
    def count_days(graph, sr, sc):   # graph, start row, start col
        stack = [(sr, sc)]
        visited[sr][sc] = True
        days = int(graph[sr][sc])

        while stack:
            r, c = stack.pop()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (0 <= nr < rows and 0 <= nc < cols) and graph[nr][nc].isdigit() and not visited[nr][nc]:
                    visited[nr][nc] = True
                    days += int(graph[nr][nc])
                    stack.append((nr, nc))

        return days

    # for each connected components(islands)
    result = []

    for r in range(rows):
        for c in range(cols):
            if maps[r][c].isdigit() and not visited[r][c]:
                result.append(count_days(maps, r, c))

    if not result:
        return [-1]

    return sorted(result)