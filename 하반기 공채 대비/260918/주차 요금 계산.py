def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60*hour + minute

def solution(fees, records):    
    accumulated_time = {}   # 누적시간
    
    # Initialization
    for record in records:
        time, number, io = record.split()
        accumulated_time[number] = 0
    
    parking_lot = {}    # 주차장
    
    for record in records:
        time, number, io = record.split()
        time = to_minute(time)
        
        # IN
        if io == "IN":
            parking_lot[number] = time
        # OUT
        else:
            accumulated_time[number] += (time - parking_lot[number])
            del parking_lot[number]     # 출차 처리
    
    out_time = to_minute("23:59")
    
    for still_in in parking_lot.keys():
        in_time = parking_lot[still_in]
        accumulated_time[still_in] += (out_time - in_time)
    
    # print(accumulated_time)
    
    base_time, base_fee, unit_time, unit_fee = fees
    
    import math
    def calc_fee(minute):
        if minute <= base_time:
            return base_fee
        else:
            minute -= base_time
            return base_fee + math.ceil(minute/unit_time)*unit_fee
    
    result = []
    
    for number in sorted(accumulated_time.keys()):
        time = accumulated_time[number]
        result.append(calc_fee(time))
        
    return result