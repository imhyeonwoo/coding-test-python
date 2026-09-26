from collections import deque

def solution(bandage, health, attacks):
    recover_time, recover_per_sec, plus = bandage
    max_health = health
    
    time = 0
    succesive_time = 0
    
    attacks = deque(attacks)    # 시간되면 공격하기 (이미 정렬되어 있음)
    
    while attacks:
        
        # 공격 시간 다가옴 (가장 먼저올 공격은 attacks[0])
        if time == attacks[0][0]:
            _, damage = attacks.popleft()
            health -= damage
            
            succesive_time = 0
            
            if health <= 0:
                return -1
        
        # 공격 시간 아닌 동안 회복하기
        else:
            # 회복하기
            health = min(health + recover_per_sec, max_health)
            succesive_time += 1

            if succesive_time == recover_time:
                health = min(health + plus, max_health)
                succesive_time = 0
                
        time += 1
    
    return health