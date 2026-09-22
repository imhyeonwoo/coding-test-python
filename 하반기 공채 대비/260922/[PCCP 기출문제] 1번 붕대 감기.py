# 틀린 나의 풀이
from collections import deque

def solution(bandage, health, attacks):
    # bandage = [시전 시간, 초당 회복량, 추가 회복량]
    # 시전 시간동안 초당 회복량 -> 시전 시간 다 채우면 추가적으로 추가 회복량만큼 증가
    recover_time, recover, plus = bandage
    
    max_health = health
    time = 0
    succesive_time = 0
    
    attacks = deque(attacks)
    
    while attacks:
        print(time, health, succesive_time)
        time += 1
        
        # 현재 체력 회복하기        
        health = min(health+recover, max_health)
        succesive_time += 1
        if succesive_time == recover_time:
            health = min(health+plus, max_health)
            succesive_time = 0
                
        # 공격 시간이 찾아옴 (남은 공격이 있어야함)
        if attacks and attacks[0][0] == time:
            _, damage = attacks.popleft()
            health -= damage    # 체력 깎임
            succesive_time = 0

# 수정 풀이 : "공격받는 초에도 회복한다는 문제" 해결
from collections import deque

def solution(bandage, health, attacks):
    # bandage = [시전 시간, 초당 회복량, 추가 회복량]
    # 시전 시간동안 초당 회복량 -> 시전 시간 다 채우면 추가적으로 추가 회복량만큼 증가
    recover_time, recover, plus = bandage
    
    max_health = health
    time = 0
    succesive_time = 0
    
    attacks = deque(attacks)
    
    while attacks:
        # print(time, health, succesive_time)
        time += 1
                
        # 공격 시간이 찾아옴 (남은 공격이 있어야함)
        if attacks and attacks[0][0] == time:
            _, damage = attacks.popleft()
            health -= damage    # 체력 깎임
            succesive_time = 0
            
            if health <= 0:
                return -1
        
        # 공격이 없는 경우에만 체력 회복
        else:  
            health = min(health+recover, max_health)
            succesive_time += 1
            
            if succesive_time == recover_time:
                health = min(health+plus, max_health)
                succesive_time = 0
        
    return health
