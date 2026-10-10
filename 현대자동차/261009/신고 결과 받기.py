def solution(id_list, report, k):
    report = set(report)

    count_dict = {}     # ID : 신고당한 횟수
    result_dict = {}

    # 초기화
    for user_id in id_list:
        count_dict[user_id] = 0
        result_dict[user_id] = 0

    for r in report:
        from_, to_ = r.split()
        count_dict[to_] += 1

    stopped = set()
    for name, num in count_dict.items():
        if num >= k:
            stopped.add(name)

    for r in report:
        from_, to_ = r.split()
        if to_ in stopped:
            result_dict[from_] += 1

    # print(result_dict)

    return list(result_dict.values())