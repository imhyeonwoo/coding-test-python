def solution(record):
    # "Enter", "Leave"면 무조건 기록에 남겨야 함
    # 아이디 : 닉네임
    
    id_name = {}
    records = []
    
    for message in record:
        if message[0] == 'E' or message[0] == 'C':
            ioc, user_id, name = message.split()
        else:
            ioc, user_id = message.split()
        
        if ioc == "Enter":
            id_name[user_id] = name
            records.append((user_id, ioc))
        
        elif ioc == "Leave":
            records.append((user_id, ioc))
        
        else:
            id_name[user_id] = name
    
    # print(id_name)
    # print(records)
    
    result = []
    
    for user_id, io in records:
        name = id_name[user_id]
        
        if io == "Enter":
            result.append(name + "님이 들어왔습니다.")
        else:
            result.append(name + "님이 나갔습니다.")
            
    return result