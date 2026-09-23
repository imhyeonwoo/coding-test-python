# 틀린 풀이
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

from collections import deque
import math

def solution(fees, records):
    parking_lot = deque([])
    base_min, base_fee, unit_min, unit_fee = fees

    fee_dict = {}   # 누적된 주차 요금
    time_dict = {}  # 누적된 주차 시간
    for record in records:
        time, number, io = record.split()
        fee_dict[number] = 0
        time_dict[number] = 0
        
    print(fee_dict)

def calc_fee(in_time, out_time):
    spent = out_time - in_time
    if spent < base_min:
        return 0
    else:
        return base_fee + (math.ceil((spent-base_min) / unit_min)) * unit_fee

    for record in records:
        time, number, io = record.split()
        time = to_minute(time)
        
        if io == "IN":
            parking_lot.append((number, time))
        else:
            while parking_lot:
                temp = parking_lot.popleft()
                if temp[0] == number:
                    fee_dict[number] += calc_fee(temp[1], time)
                    time_dict[number] += 
                    break
                else:
                    parking_lot.append(temp)
        
        print(parking_lot)
        print(fee_dict)

# 수정 풀이
def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(fees, records):
    base_time, base_fee, unit_time, unit_fee = map(int, fees)
    
    in_dict = {}
    time_dict = {}  # 누적 시간
    
    # 초기화
    for record in records:
        time, number, io = record.split()
        time_dict[number] = 0
    
    # 차례대로 처리
    for record in records:
        time, number, io = record.split()
        time = to_minute(time)
        
        if io == "IN":
            in_dict[number] = time
        else:   # OUT -> in_dict에서 입차 시간 찾기
            in_time = in_dict[number]
            del in_dict[number]
            time_dict[number] += time-in_time   # 여기서 time은 출차 시간
            
    # 아직 출차 안한 차량 있는 경우
    end_time = to_minute("23:59")
    for left in in_dict:
        in_time = in_dict[left]
        time_dict[left] += (end_time-in_time)
        
    # print(time_dict)
    # print(sorted(time_dict))
    
    import math
    def calc_fee(time): # time : 누적시간
        if time <= base_time:
            return base_fee
        else:
            return base_fee + math.ceil((time-base_time)/unit_time)*unit_fee
    
    result = []
    for number in sorted(time_dict):
        result.append(calc_fee(time_dict[number]))
        
    return result