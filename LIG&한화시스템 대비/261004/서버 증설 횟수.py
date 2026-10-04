def solution(players, m, k):
    servers = [0] * 24
    
    cnt = 0
    
    for i in range(24):
        server_now = servers[i]
        server_need = players[i] // m
        
        if server_now >= server_need:
            continue
        else:
            server_add = server_need - server_now
            cnt += server_add
            
            for j in range(i, min(i+k, 24)):
                servers[j] += server_add
    
    return cnt