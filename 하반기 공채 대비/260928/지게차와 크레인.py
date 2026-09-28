def solution(storage, requests):
    rows = len(storage)
    cols = len(storage[0])
    
    # 지게차 -> 빈칸들 찾아다니면서 각 빈칸마다 상하좌우에 target 있으면 없애기
        # 바로 없애면 계속 파고들어서 한 번에 빈칸으로 처리해줘야함
    # 크레인 -> 그냥 탐색하다가 target 찾으면 없애기
    
    # 빈칸(.)으로 둘러싸기
    rows += 2
    cols += 2
    maps = [['.'] * cols for _ in range(rows)]
    
    for r in range(1, rows-1):
        for c in range(1, cols-1):
            maps[r][c] = storage[r-1][c-1]
            
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    def zigae(graph, row, col):
        # (0, 0)부터 빈칸 Graph Search -> 빈칸 찾으면 그 빈칸 주변으로 target 있는지 검사
        stack = []  # 빈칸 위치 넣기
        visited = [[False] * cols for _ in range(rows)]
        delete = set()

        stack.append((0, 0))
        visited[0][0] = True

        while stack:
            r, c = stack.pop()

            for i in range(4):
                dr, dc = directions[i]
                nr, nc = r+dr, c+dc
                
                # (nr,nc)가 maps 밖에 위치하면 무시
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue
                # (nr,nc) 이미 방문했어도 무시
                if visited[nr][nc]:
                    continue
                # (nr,nc)가 빈칸이면 stack에
                if maps[nr][nc] == '.' and not visited[nr][nc]:
                    visited[nr][nc] = True
                    stack.append((nr, nc))
                # (nr,nc)가 target이면 delete에
                elif maps[nr][nc] == target:
                    delete.add((nr, nc))
        
        return delete
                        

    # 각 요청마다 처리
    for request in requests:
        # for i in range(rows):
        #     print(maps[i])
        # print()
        
        target = request[0]
        
        # 크레인
        if len(request) == 2:
            for r in range(1, rows-1):
                for c in range(1, cols-1):
                    if maps[r][c] == target:
                        maps[r][c] = '.'
                        
        # 지게차
        else:
            delete = zigae(maps, 0, 0)
            
            for r, c in delete:
                maps[r][c] = '.'
                
    # for i in range(rows):
    #     print(maps[i])
    
    answer = 0
    
    for r in range(1, rows-1):
        for c in range(1, cols-1):
            if maps[r][c] != '.':
                answer += 1
    
    return answer