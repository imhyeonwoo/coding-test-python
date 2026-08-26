'''
https://school.programmers.co.kr/learn/courses/30/lessons/178871
'''
# 풀이
def solution(players, callings):
    rank = {}
    for i, name in enumerate(players):
        rank[name] = i
    # print(f"초기:{rank}")
    
    for call in callings:
        idx = rank[call]
        front = players[idx-1]
        rank[call] -= 1
        rank[front] += 1
        players[idx-1] = call
        players[idx] = front
    # print(rank)
    
    return players