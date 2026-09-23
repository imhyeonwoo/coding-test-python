from collections import deque

def solution(bandage, health, attacks):
    recover_time, recover, plus = bandage   # 시전 시간, 초당 회복량, 추가 회복량
    maximum_health = health
    
    attacks = deque(attacks)
    
    time = 0
    succesive_time = 0
    
    while attacks:
        
        time += 1
        
        # 공격 시간이 왔다면
        if attacks and attacks[0][0] == time:
            _, damage = attacks.popleft()
            
            health -= damage
            succesive_time = 0
            
            if health <= 0:
                return -1
        
        else:  
            # 체력 회복하기
            health = min(health + recover, maximum_health)
            succesive_time += 1

            if succesive_time == recover_time:
                health = min(health + plus, maximum_health)
                succesive_time = 0
            
    return health