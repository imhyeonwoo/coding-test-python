'''
다음 그림과 같이 지뢰가 있는 지역과 지뢰에 인접한 위, 아래, 좌, 우 대각선 칸을 모두 위험지역으로 분류합니다.
지뢰는 2차원 배열 board에 1로 표시되어 있고 board에는 지뢰가 매설 된 지역 1과, 지뢰가 없는 지역 0만 존재합니다.
지뢰가 매설된 지역의 지도 board가 매개변수로 주어질 때, 안전한 지역의 칸 수를 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120866
'''
# 조금 틀린 나의 풀이 : 개짜침
def solution(board):
    n = len(board)
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                if 0 <= i-1 < n and 0 <= j-1 < n and 0 <= j+1 < n:
                    if board[i-1][j-1] == 0:
                        board[i-1][j-1] = 2
                    if board[i-1][j] == 0:
                        board[i-1][j] = 2
                    if board[i-1][j+1] == 0:
                        board[i-1][j+1] = 2
                        
                if 0 <= j-1 < n and 0 <= j+1 < n:
                    if board[i][j-1] == 0:
                        board[i][j-1] = 2
                    if board[i][j+1] == 0:
                        board[i][j+1] = 2
                    
                if 0 <= i+1 < n and 0 <= j-1 < n and 0 <= j+1 < n:
                    if board[i+1][j-1] == 0:
                        board[i+1][j-1] = 2
                    if board[i+1][j] == 0:
                        board[i+1][j] = 2
                    if board[i+1][j+1] == 0:
                        board[i+1][j+1] = 2
    answer = 0
    for i in range(n):
        for j in range(n):
            if board[i][j] != 0:
                answer += 1
    return n**2 - answer

# 현재 코드를 최대한 유지한 수정 코드
def solution(board):
    n = len(board)

    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                # 왼쪽 위
                if 0 <= i - 1 < n and 0 <= j - 1 < n:
                    if board[i - 1][j - 1] == 0:
                        board[i - 1][j - 1] = 2

                # 위
                if 0 <= i - 1 < n:
                    if board[i - 1][j] == 0:
                        board[i - 1][j] = 2

                # 오른쪽 위
                if 0 <= i - 1 < n and 0 <= j + 1 < n:
                    if board[i - 1][j + 1] == 0:
                        board[i - 1][j + 1] = 2

                # 왼쪽
                if 0 <= j - 1 < n:
                    if board[i][j - 1] == 0:
                        board[i][j - 1] = 2

                # 오른쪽
                if 0 <= j + 1 < n:
                    if board[i][j + 1] == 0:
                        board[i][j + 1] = 2

                # 왼쪽 아래
                if 0 <= i + 1 < n and 0 <= j - 1 < n:
                    if board[i + 1][j - 1] == 0:
                        board[i + 1][j - 1] = 2

                # 아래
                if 0 <= i + 1 < n:
                    if board[i + 1][j] == 0:
                        board[i + 1][j] = 2

                # 오른쪽 아래
                if 0 <= i + 1 < n and 0 <= j + 1 < n:
                    if board[i + 1][j + 1] == 0:
                        board[i + 1][j + 1] = 2

    answer = 0

    for i in range(n):
        for j in range(n):
            if board[i][j] == 0:
                answer += 1

    return answer