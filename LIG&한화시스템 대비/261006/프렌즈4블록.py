def solution(m, n, board):
    rows = m
    cols = n

    maps = [['']*cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            maps[i][j] = board[i][j]

    search_dir = [(0, 1), (1, 0), (1, 1)]

    def can(graph, r, c):
        target = graph[r][c]

        if target == '.':
            return False

        # (dr,dc) 기준으로 (0,1), (1,0), (1,1)
        # 찾고 지울 (r,c) 쌍 저장 후에 한 번에 지우기
        valid = True
        delete_locations = [(r, c)]

        for dr, dc in search_dir:
            nr, nc = r + dr, c + dc

            if (0 <= nr < rows and 0 <= nc < cols) and graph[nr][nc] == target:
                delete_locations.append((nr, nc))
            else:
                valid = False
                break

        if valid:
            return delete_locations

    cnt = 0

    while True:

        delete_in_this_turn = set()

        for i in range(rows):
            for j in range(cols):
                delete_locations = can(maps, i, j)

                if delete_locations:
                    for r, c in delete_locations:
                        delete_in_this_turn.add((r, c))

        # print(delete_in_this_turn)
        if len(delete_in_this_turn) == 0:
            break

        # 삭제하기
        for r, c in delete_in_this_turn:
            maps[r][c] = '.'
            cnt += 1

        # 아래로
        for c in range(cols):
            new_col = []
            for i in range(rows):
                if 'A' <= maps[i][c] <= 'Z':
                    new_col.append(maps[i][c])

            start = rows-1

            while new_col:
                maps[start][c] = new_col.pop()
                start -= 1

            while start >= 0:
                maps[start][c] = '.'
                start -= 1

        # for i in range(rows):
        #     print(maps[i])
        # print()

    # for i in range(rows):
    #     print(maps[i])

    return cnt