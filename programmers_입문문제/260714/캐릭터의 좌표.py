'''
머쓱이는 RPG게임을 하고 있습니다. 
게임에는 up, down, left, right 방향키가 있으며 각 키를 누르면 위, 아래, 왼쪽, 오른쪽으로 한 칸씩 이동합니다. 
예를 들어 [0,0]에서 up을 누른다면 캐릭터의 좌표는 [0, 1], down을 누른다면 [0, -1], 
left를 누른다면 [-1, 0], right를 누른다면 [1, 0]입니다. 

머쓱이가 입력한 방향키의 배열 keyinput와 맵의 크기 board이 매개변수로 주어집니다. 
캐릭터는 항상 [0,0]에서 시작할 때 키 입력이 모두 끝난 뒤에 캐릭터의 좌표 [x, y]를 return하도록 solution 함수를 완성해주세요.

[0, 0]은 board의 정 중앙에 위치합니다. 
예를 들어 board의 가로 크기가 9라면 캐릭터는 왼쪽으로 최대 [-4, 0]까지 오른쪽으로 최대 [4, 0]까지 이동할 수 있습니다.
'''
'''
핵심: 경계가 있는 이동 문제에서는 현재 위치가 유효한지를 검사하기보다, 
                            다음 위치가 유효한지 또는 해당 방향으로 이동 가능한지를 검사한다.
https://school.programmers.co.kr/learn/courses/30/lessons/120861
'''
# 틀린 나의 풀이
def solution(keyinput, board):
    x, y = 0, 0
    # print(-board[0]//2 + 1, board[0]//2)
    # print(-board[1]//2 + 1, board[1]//2)
    for dir in keyinput:
        if x not in range(-board[0]//2 + 1, board[0]//2 + 1):
            continue
        if y not in range(-board[1]//2 + 1, board[1]//2 + 1):
            continue
        if dir == "up":
            y += 1
        elif dir == "down":
            y -= 1
        elif dir == "right":
            x += 1
        else:
            x -+ 1
    return [x, y]

'''
문제점 : 현재 위치가 정상인지 검사하는 게 아니라 이동하려는 방향으로 한 칸 갈 수 있는지 검사해야 함
        그리고 -board[0]//2 + 1로 하는게 아니라 -(board[0]//2)가 더 바람직함
'''

