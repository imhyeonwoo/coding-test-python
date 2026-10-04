def solution(record):
    name_id ={}
    result = []
    
    for message in record:
        if message[0] == 'E' or message[0] == 'C':
            elc, user_id, name = message.split()
        else:
            elc, user_id = message.split()
        
        if elc == "Enter":
            name_id[user_id] = name
            result.append((user_id, elc))
        elif elc == "Leave":
            result.append((user_id, elc))
        else:
            name_id[user_id] = name
    
    answer = []
    
    for user_id, el in result:
        name = name_id[user_id]
        
        if el == "Enter":
            answer.append(name + "님이 들어왔습니다.")
        else:
            answer.append(name + "님이 나갔습니다.")
        
    return answer