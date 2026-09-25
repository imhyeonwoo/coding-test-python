# 떠올린데까지...
def decrease(num):
    return num-1

def solution(rows, columns, queries):
    # 행렬부터 만들기
    array = [[] for _ in range(rows)]
    start = 1
    for i in range(rows):
        array[i] = list(range(start, start+columns))
        start += columns
        
    '''
    (2,2) (5,4) -> (1,1) (4,3)
    row가 1~4 and col이 1~3
    11 12 13
    21    23
    31    33
    41 42 43
    
    (11 12) (13)
    (21)    (23)
    (31)    (33)
    (41) (42 43)
    '''
    
    for query in queries:
        sr, sc, fr, fc = map(decrease, query)
        # 오른쪽 한 칸 이동 : sc <= col < fc and row == sr
        # 아래로 한 칸 이동 : sr <= row < fr and col == fc
        # 왼쪽으로 한 칸 이동 : sc < col <= fc and row == fr
        # 위로 한 칸 이동 : sr < row <= fr and col == sc


# 수정 코드
def decrease(num):
    return num - 1


def solution(rows, columns, queries):
    # 1. 행렬 초기화
    array = [[] for _ in range(rows)]
    start = 1

    for i in range(rows):
        array[i] = list(range(start, start + columns))
        start += columns

    answer = []

    # 2. 각 쿼리 순서대로 회전
    for query in queries:
        sr, sc, fr, fc = map(decrease, query)

        # 시작 위치의 숫자를 보관
        prev = array[sr][sc]
        minimum = prev

        # ① 오른쪽 이동 (위쪽 변)
        for col in range(sc + 1, fc + 1):
            array[sr][col], prev = prev, array[sr][col]
            minimum = min(minimum, prev)

        # ② 아래쪽 이동 (오른쪽 변)
        for row in range(sr + 1, fr + 1):
            array[row][fc], prev = prev, array[row][fc]
            minimum = min(minimum, prev)

        # ③ 왼쪽 이동 (아래쪽 변)
        for col in range(fc - 1, sc - 1, -1):
            array[fr][col], prev = prev, array[fr][col]
            minimum = min(minimum, prev)

        # ④ 위쪽 이동 (왼쪽 변)
        for row in range(fr - 1, sr - 1, -1):
            array[row][sc], prev = prev, array[row][sc]
            minimum = min(minimum, prev)

        # 해당 회전에서 이동한 숫자 중 최솟값
        answer.append(minimum)

    return answer