def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60 * hour + minute

import math

def solution(fees, records):
    base_time, base_fee, unit_time, unit_fee = fees
    
    def calc_fee(time):
        if time <= base_time:
            return base_fee
        else:
            return base_fee + math.ceil((time - base_time) / unit_time) * unit_fee
    
    accumulated_time = {}   # 차번호 : 누적 주차 시간
    in_time = {}        # IN이면 넣고 OUT이면 del하기, 번호:입차시간
    
    # Initialization
    for record in records:
        _, number, _ = record.split()
        accumulated_time[number] = 0
    
    for record in records:
        # print("누적시간 : ", accumulated_time)
        # print("입차시간 : ", in_time)
        # print()
        
        time, number, io = record.split()
        time = to_minute(time)
        
        if io == "IN":
            in_time[number] = time
        else:
            accumulated_time[number] += (time - in_time[number])
            del in_time[number]
    
#     print("누적시간 : ", accumulated_time)
#     print(in_time)
    
    # 아직 출차 안한 차 -> "23:59" 출차로 처리
    out_time = to_minute("23:59")
    
    if in_time:
        for number in in_time:
            accumulated_time[number] += (out_time - in_time[number])
            
    # print("누적시간 : ", accumulated_time)
    
    result = []
    
    for number in sorted(accumulated_time.keys()):
        result.append(calc_fee(accumulated_time[number]))
    
    return result