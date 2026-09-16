'''
https://school.programmers.co.kr/learn/courses/30/lessons/142085
'''
# 틀린 나의 풀이 : 40.6 / 100.0
def solution(n, k, enemy):
    N = len(enemy)  # 총 라운드 수, 피해 볼 수 있는 라운드 개수는 N - k
    
    answer = 0
    i = 0
    
    while n >= 0 and i < N:
        damage = enemy[i]
        if n < damage:
            if k > 0:
                k -= 1
                answer += 1
                i += 1
            else:
                break
        else:
            n -= damage
            answer += 1
            i += 1
        
    return answer
'''
Greedy 조건이 잘못됨
- "막을 수 없을 때 현재 라운드에 무적권 사용"
이 아니라
- "막을 수 없는 순간, 지금까지 지나온 라운드 중 가장 큰 적에게 무적권을 사용"

- 근데 이미 지나간 라운드에 어떻게 무적권을 씀?
    - 실제로 시간을 되돌리는 게 아니라 계산만 되돌리면 됨
'''

# 개선 풀이 1
import heapq

def solution(n, k, enemy):
    N = len(enemy)

    answer = 0
    i = 0
    heap = []

    while i < N:
        damage = enemy[i]

        # 일단 병사로 막았다고 가정
        n -= damage
        heapq.heappush(heap, -damage)

        # 병사가 부족하면
        if n < 0:
            if k > 0:
                # 지금까지 가장 큰 공격에 무적권을 쓴 것으로 변경
                largest = -heapq.heappop(heap)
                n += largest
                k -= 1
            else:
                break

        answer += 1
        i += 1

    return answer

# 개선 풀이 2
import heapq

def solution(n, k, enemy):
    heap = []
    
    count = 0
    
    for damage in enemy:
        n -= damage
        heapq.heappush(heap, -damage)
        
        if n < 0:
            if k > 0:
                recover = -heapq.heappop(heap)   # 제일 이득인 놈으로
                k -= 1  # 무적권 하나 소모
                n += recover    # 회복
            else:   # 무적권 없으면 그냥 죽어야함...
                break
        
        count += 1  # count += 1이 if 바깥에 있어서 정말 막아낸 라운드만 카운트
        
    return count