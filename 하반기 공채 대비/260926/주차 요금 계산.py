import math     # 올림 연산(ceil)

def to_minute(time):
    hour, minute = map(int, time.split(':'))
    return 60 * hour + minute

def solution(fees, records):
    '''
    각 차 번호마다 누적시간 구하기
    - 초기 : 각 번호마다 누적시간 0
    - io == "IN"  ->
    - io == "OUT" -> 입차한 차 중에 들어온 시간 찾아서 누적시간에 차이만큼 더해주기 -> 이후 목록에서 제거
    '''
    
    accumulated_time = {}
    in_time = {}
    
    # Initialization
    for record in records:
        _, number, _ = record.split()
        accumulated_time[number] = 0
        
    # 처리
    for record in records:
        time, number, io = record.split()
        time = to_minute(time)
        
        if io == "IN":
            in_time[number] = time
        else:
            accumulated_time[number] += (time - in_time[number])
            del in_time[number]     # 출차 처리
    
    # print(accumulated_time)
    
    # 23:59까지 안 나온 차 처리
    # print(in_time)
    forced_out_time = to_minute("23:59")
    
    for number in in_time.keys():
        accumulated_time[number] += (forced_out_time - in_time[number])
        
    # print(accumulated_time)
    
    # 누적시간 별 요금 계산하기
    base_time, base_fee, unit_time, unit_fee = fees
    
    def calc_fees(time):
        if time <= base_time:
            return base_fee
        
        return base_fee + math.ceil((time - base_time) / unit_time) * unit_fee
    
    answer = []
    
    for number in sorted(accumulated_time.keys()):
        answer.append(calc_fees(accumulated_time[number]))
    
    return answer