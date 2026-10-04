def to_day(date):
    year, month, day = map(int, date.split('.'))
    return 12*28*year + 28*month + day

def solution(today, terms, privacies):
    today = to_day(today)
    
    term_dict = {}
    
    for term in terms:
        name, month = term.split()
        month = 28*int(month)
        term_dict[name] = month
        
    result = []
    
    for i, privacy in enumerate(privacies):
        start_date, name = privacy.split()
        start_date = to_day(start_date)
        
        if today - start_date >= term_dict[name]:
            result.append(i+1)
    
    return result