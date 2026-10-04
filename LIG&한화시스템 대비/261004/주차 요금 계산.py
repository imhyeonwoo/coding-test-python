import math

def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60 * hour + minute

def solution(fees, records):
    accumulated_time = {}
    in_time = {}
    
    # Initialization
    for record in records:
        _, number, _ = record.split()
        accumulated_time[number] = 0
    
    # Calculate Accumulated Time
    for record in records:
        time, number, io = record.split()
        time = to_minute(time)
        
        if io == "IN":
            in_time[number] = time
        else:
            accumulated_time[number] += (time - in_time[number])
            del in_time[number]
    
    # print(in_time)
    # print(accumulated_time)
    
    # Force in-cars to go out
    forced_out_time = to_minute("23:59")
    
    for number, time in in_time.items():
        accumulated_time[number] += (forced_out_time - time)
    
    base_time, base_fee, unit_time, unit_fee = fees
    
    def calc_fee(time):
        if time <= base_time:
            return base_fee
        
        return base_fee + math.ceil((time - base_time) / unit_time) * unit_fee
    
    answer = []
    
    for number in sorted(accumulated_time.keys()):
        answer.append(calc_fee(accumulated_time[number]))
    
    return answer