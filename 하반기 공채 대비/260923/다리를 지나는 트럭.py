from collections import deque

def solution(bridge_length, weight, truck_weights):
    truck = deque(truck_weights)
    bridge = deque([0] * bridge_length)
    
    current_weight = 0
    
    time = 0
    
    # 대기 트럭 남아있음 or 다리 위에 트럭 남아있음
    while truck or current_weight > 0:
        time += 1   # 시간은 계속 흐름
        
        # 현재 다리에서 나가는 트럭
        out_truck = bridge.popleft()
        current_weight -= out_truck
        
        # 대기 트럭 아직 있음 -> 현재 무게에 추가했을 때 weight 이하일 때만 가능 (안되면 마찬가지로 0 추가)
        if truck:
            front_truck = truck[0]
            if current_weight + front_truck <= weight:
                truck.popleft()
                bridge.append(front_truck)
                current_weight += front_truck
            else:
                bridge.append(0)
        
        # 대기 트럭 더 이상 없음 -> 그냥 bridge에 0 추가(bridge의 길이 bridge_length만큼 유지해야함)
        else:
            bridge.append(0)
            
    return time