from collections import deque

def solution(bridge_length, weight, truck_weights):
    time = 0
    truck_weights = deque(truck_weights)
    bridge = deque([0]*bridge_length)
    current_weight = 0
    
    # 언제까지? -> 대기 트럭 있거나 다리 건너는 중인 트럭 있는 동안
    while truck_weights or current_weight > 0:
        time += 1   # 시간은 계속 흐른다
        # 현재 bridge에서 나가는 트럭 -> 다리 위 총 무게도 그만큼 줄어듦 (안 나가면 그냥 0 감소)
        out_truck = bridge.popleft()
        current_weight -= out_truck
        
        # 아직 대기 트럭이 있다면? -> 다리 위에 올라갈 수 있을 때 vs 못 올라갈 때
        if truck_weights:
            next_truck = truck_weights[0]
            # 올라갈 수 있는 경우 : 무게합이 weight 이하 -> 현재 무게 증가
            if current_weight + next_truck <= weight:
                truck_weights.popleft()    # 대기 트럭에서 삭제
                current_weight += next_truck
                bridge.append(next_truck)
            else:
                bridge.append(0)
        # 대기 트럭이 없다면? -> 새로 들어올 트럭은 없지만, current_weight가 0이 되어야함...
        else:
            bridge.append(0)
            
    return time