'''
https://school.programmers.co.kr/learn/courses/30/lessons/87946
'''
# 완전 틀린 나의 풀이 : 아이디어 자체도 잘못됨...
def solution(k, dungeons):
    '''
    k - 소모들 중에서 나머지 최소 필요보다 큰게 가장 많은 순으로?
    '''
    needs, spends = zip(*dungeons)
    while k >= min(spends):
        print(dungeons, k, end = " ")
        
        N = len(dungeons)
        count = []
        
        
        for i in range(N):
            cnt = 0
            temp = k - spends[i]
            for j in range(N):
                if j != i:
                    if temp > needs[j]:
                        cnt += 1
            count.append(cnt)
        print(count, end = " ")     
        optimal_index = count.index(max(count))
        print(optimal_index)
        k -= spends[optimal_index]
        dungeons[optimal_index] = [0, 9999]

'''
- 던전 방문 순서에 따라 결과 달라짐 : "어떤 던전을 먼저 방문해야할까?"
- Greedy한 기준이 있는가? (즉, 먼저 방문할 던전을 고를 기준이 있는가?)
    - Greedy : (미래를 내다보지 않고) 지금 당장 가장 좋아 보이는 선택을 반복해서 문제를 푸는 것
    - ex) 최소 피로도 필요도 기준?, 소모 피로도 낮은 순?
        - 명확하지 않고 찾기 힘듦
- 따라서 어차피 최대 8개, 8! = 40320개이므로 "완전탐색"을 하자
- itertools.permutaions 사용
'''

# 풀이1 : 순열(Permutations)을 이용한 완전탐색 풀이
from itertools import permutations

def solution(k, dungeons):
    temp = []
    for order in permutations(dungeons):
        hp = k
        cnt = 0
        # print(order)
        for need, spend in order:
            if hp >= need:
                hp -= spend
                cnt += 1
                temp.append(cnt)
            else:
                break
    return max(temp)

# 풀이2 : 백트래킹 (추후 공부하자)
def solution(k, dungeons):
    N = len(dungeons)
    visited = [False] * N
    answer = 0

    def dfs(fatigue, count):
        nonlocal answer

        answer = max(answer, count)

        for i in range(N):
            need, spend = dungeons[i]

            if not visited[i] and fatigue >= need:
                visited[i] = True
                dfs(fatigue - spend, count + 1)
                visited[i] = False

    dfs(k, 0)

    return answer