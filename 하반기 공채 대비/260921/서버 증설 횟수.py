from collections import deque

def solution(players, m, k):
    
    server = 0  # 현재 운영 중인 서버 개수
    active_servers = deque([])  # (만료시간, 서버 대수)
    
    count = 0   # 답
    
    for i, player in enumerate(players):    # i: 시점, player: i시점의 플레이어 수
        # i 시점에 반납해야할 서버는 반납하기
        while active_servers and active_servers[0][0] <= i:
            _, server_num = active_servers.popleft()
            server -= server_num
        
        # 현재 필요한 최소 서버 개수
        min_need = player // m
        
        # 서버 개수가 부족
        if server < min_need:
            additional = min_need - server
            server += additional
            active_servers.append((i+k, additional))    # i시점에 증설한 서버는 i+k 때 끝남
            # queue -> 앞에 있는 것들이 제일 과거
            
            count += additional
    
    return count

# 다른 사람 풀이(좋음)
def solution(players, m, k):
    answer = 0
    servers = [0] * 24
    for i, player in enumerate(players):
        servers_required = player // m
        servers_now = servers[i]
        if servers_now < servers_required:
            servers_added = servers_required - servers_now
            answer += servers_added
            for j in range(i, min(i + k, 24)):
                servers[j] += servers_added
    return answer


def solution(players, m, k):
    servers = [0] * 24
    
    count = 0
    
    for i, player in enumerate(players):
        servers_required = player // m
        servers_now = servers[i]
        
        if servers_now < servers_required:
            additional_servers = servers_required - servers_now
            count += additional_servers
            
            # for j in range(i, i+k):
            for j in range(i, min(i+k, 24)):
                servers[j] += additional_servers
    
    return count