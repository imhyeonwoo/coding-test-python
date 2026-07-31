'''
https://school.programmers.co.kr/learn/courses/30/lessons/161990
맞추긴 했는데 코드가 좀 지저분한 듯...
'''
# 나의 풀이
def solution(wallpaper):
    print(wallpaper)
    a = len(wallpaper)      # 세로(x축)
    b = len(wallpaper[0])   # 가로(y축)
    
    sero = []
    garo = []
    for wall in wallpaper:
        temp = []
        for i in range(b):
            if wall[i] == "#":
                sero.append(i)
    luy = min(sero)
    rdy = max(sero) + 1
    
    for i in range(b):
        for j in range(a):
            if wallpaper[j][i] == "#":
                garo.append(j)
    
    lux = min(garo)
    rdx = max(garo) + 1
    
    return [lux, luy, rdx, rdy]

# 다듬은 코드
def solution(wallpaper):
    height = len(wallpaper)
    width = len(wallpaper[0])

    rows = []
    cols = []

    for row in range(height):
        for col in range(width):
            if wallpaper[row][col] == "#":
                rows.append(row)
                cols.append(col)

    lux = min(rows)
    luy = min(cols)
    rdx = max(rows) + 1
    rdy = max(cols) + 1

    return [lux, luy, rdx, rdy]

# 최종 개선 코드
def solution(wallpaper):
    rows, cols = [], []

    for row_idx, row in enumerate(wallpaper):
        for col_idx, cell in enumerate(row):
            if cell == "#":
                rows.append(row_idx)
                cols.append(col_idx)

    return [
        min(rows),
        min(cols),
        max(rows) + 1,
        max(cols) + 1
    ]