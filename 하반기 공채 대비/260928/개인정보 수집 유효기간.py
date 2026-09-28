def to_day(date):
    year, month, day = map(int, date.split('.'))
    year -= 2000
    return 12*28*year + 28*month + day    

def solution(today, terms, privacies):
    # 오늘날짜로 파기해야할 개인정보 번호들 구하기
    today = to_day(today)
    
    term_dict = {}
    
    for term in terms:
        kind, date = term.split()
        term_dict[kind] = int(date) * 28
    
    result = []
    
    for i, privacy in enumerate(privacies, 1):  # i가 1부터 시작
        start_date, kind = privacy.split()
        start_date = to_day(start_date)
        
        time_past = today - start_date
        # print(i, time_past, term_dict[kind])
        if time_past >= term_dict[kind]:
            result.append(i)
    
    return result