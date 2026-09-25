from collections import deque

def solution(bridge_length, weight, truck_weights):
    # 다리 길이 : bridge_length 고정
    # 다리 하중 : 최대 weight
    
    # 대기트럭 -> 앞에서부터 -> queue
    
    trucks = deque(truck_weights)
    bridge = deque([0] * bridge_length)     # 0 0 0 0 ... 0 0
    current_weight = 0
    
    time = 0
    
    # 다리 위의 한 칸 하나씩 뺴기, 대기트럭 하나씩 다리에 올리기(조건 통과 시)
    # => 언제까지?? -> 대기 트럭 남아있는 동안 or 대기 트럭 다 나가도 다리 위에 트럭 있는동안(즉, current_weight > 0)
    
    while trucks or current_weight > 0:
        time += 1
        
        # 현재 다리에서 나가는 트럭 : 없으면 자연스럽게 0이 나가므로 무게 변화 없음
        out_truck = bridge.popleft()
        current_weight -= out_truck
        
        # 대기트럭 조건 맞으면 다리 위로 -> 일단 그 전에 트럭 남아있는지부터 확인
        if trucks:
            front_truck = trucks[0]
            
            if current_weight + front_truck <= weight:
                trucks.popleft()
                bridge.append(front_truck)
                current_weight += front_truck
            else:
                bridge.append(0)    # bridge의 길이 계속 유지해줘야 하니 0 append하기
        
        # 대기트럭 없더라도 bridge 한 칸씩 시간 흐름에 맞게 움직여야해서
        else:
            bridge.append(0)
    
    return time