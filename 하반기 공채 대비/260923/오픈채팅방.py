def solution(record):
    name_dict = {}

    printer = {
        "Enter": "님이 들어왔습니다.",
        "Leave": "님이 나갔습니다."
    }

    # 1. 최종 닉네임 갱신
    for rec in record:
        parts = rec.split()

        ioc = parts[0]
        uid = parts[1]

        if ioc == "Enter" or ioc == "Change":
            name_dict[uid] = parts[2]

    # 2. 최종 닉네임으로 메시지 생성
    answer = []

    for rec in record:
        parts = rec.split()

        ioc = parts[0]
        uid = parts[1]

        if ioc != "Change":
            answer.append(name_dict[uid] + printer[ioc])

    return answer