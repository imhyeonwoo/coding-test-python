def solution(dirs):
    dir_dict = {    # (dx, dy)
        'U': (0, 1), 'D': (0, -1),
        'R': (1, 0), 'L': (-1, 0)
    }

    x, y = 0, 0

    visited = set()
    result = 0

    for d in dirs:
        dx, dy = dir_dict[d]
        # 벡터 : ((x,y), (nx, ny)) -> (x,y,nx,ny), (nx,ny,x,y)

        if -5 <= x + dx <= 5 and -5 <= y + dy <= 5:
            nx, ny = x + dx, y + dy

            if (x,y,nx,ny) not in visited and (nx,ny,x,y) not in visited:
                result += 1
                visited.add((x,y,nx,ny))
                visited.add((nx,ny,x,y))
            x, y = nx, ny

    return result

# 좌표 방문 문제가 아니라 간선(길) 방문 문제
# 한 길은 (출발좌표, 도착좌표)로 표현
# 반대 방향도 같은 길이므로 양방향 모두 visited에 저장