from collections import deque


''' distance[다음 칸] = distance[현재 칸] + 1 '''
def bfs(maze):
    n = len(maze)
    m = len(maze[0])

    distance = [[0] * m for _ in range(n)]
    distance[0][0] = 1

    queue = deque([(0,0)])

    # 대각선으로 어차피 이동 못하니
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        x, y = queue.popleft()

        # for i in range(4):
        for dx, dy in directions:
            # dx, dy = directions[i]
            nx = x + dx
            ny = y + dy

            if nx < 0 or nx >= n or ny < 0 or ny >= m:
                continue

            if maze[nx][ny] == 0:
                continue

            if distance[nx][ny] != 0:   # 이미 방문한 칸이면 다시 가지 말라
                continue

            distance[nx][ny] = distance[x][y] + 1
            queue.append((nx, ny))

    return distance[n-1][m-1]   # 최종 누적 거리

def main():
    maze = [            # 시작 : (0,0), 종료 : (N-1,M-1) / 괴물 있으면 0, 없으면 1
        [1,0,1,0,1,0],
        [1,1,1,1,1,1],
        [0,0,0,0,0,1],
        [1,1,1,1,1,1],
        [1,1,1,1,1,1]
    ]
    
    print(bfs(maze))

if __name__ == "__main__":
    main()