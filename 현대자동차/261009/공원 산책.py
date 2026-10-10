def solution(park, routes):
    rows = len(park)
    cols = len(park[0])

    for r in range(rows):
        for c in range(cols):
            if park[r][c] == 'S':
                start = (r, c)
                break

    directions = {  # (dr, dc)
        'N': (-1, 0), 'S': (1, 0),
        'W': (0, -1), 'E': (0, 1)
    }

    row, col = start

    for route in routes:
        op, n = route.split()
        dr, dc = directions[op]
        n = int(n)

        valid = True
        temp_r, temp_c = row, col

        for _ in range(n):
            nr, nc = temp_r + dr, temp_c + dc

            if not (0 <= nr < rows and 0 <= nc < cols):
                valid = False
                break

            if park[nr][nc] == 'X':
                valid = False
                break

            temp_r, temp_c = nr, nc

        if valid:
            row, col = temp_r, temp_c

    return [row, col]