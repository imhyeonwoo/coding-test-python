# https://school.programmers.co.kr/learn/courses/30/lessons/178871

def solution(players, callings):
    grades = {}
    for i, player in enumerate(players):
        grades[player] = i
    
    for call in callings:
        idx = grades[call] # 원래 등수
        
        # 선두 선수 불릴 일 없으므로 idx >= 1
        front_player = players[idx-1]
        grades[call] -= 1
        grades[front_player] += 1
        
        players[idx-1], players[idx] = players[idx], players[idx-1]
        
        
    return players