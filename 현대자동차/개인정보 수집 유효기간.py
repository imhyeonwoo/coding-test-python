def to_day(date):
    year, month, day = map(int, date.split('.'))
    year -= 2000
    return 12*28*year + 28*month + day

def solution(today, terms, privacies):
    today = to_day(today)

    term_dict = {}

    for term in terms:
        name, month = term.split()
        term_dict[name] = 28* int(month)

    result = []

    for i, privacy in enumerate(privacies):
        date, name = privacy.split()
        date = to_day(date)

        time_passed = today - date

        if time_passed >= term_dict[name]:
            result.append(i+1)

    return result