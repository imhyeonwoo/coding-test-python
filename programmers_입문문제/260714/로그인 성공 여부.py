'''
머쓱이는 프로그래머스에 로그인하려고 합니다. 
머쓱이가 입력한 아이디와 패스워드가 담긴 배열 id_pw와 회원들의 정보가 담긴 2차원 배열 db가 주어질 때, 
다음과 같이 로그인 성공, 실패에 따른 메시지를 return하도록 solution 함수를 완성해주세요.

아이디와 비밀번호가 모두 일치하는 회원정보가 있으면 "login"을 return합니다.
로그인이 실패했을 때 아이디가 일치하는 회원이 없다면 “fail”를, 
아이디는 일치하지만 비밀번호가 일치하는 회원이 없다면 “wrong pw”를 return 합니다.

https://school.programmers.co.kr/learn/courses/30/lessons/120883
'''
# 틀린 나의 풀이 : 점수 : 75/100
def solution(id_pw, db):
    ids, pws = map(list, zip(*db))
    user_id, user_pw = id_pw        # 왜 * 없어도됨??
    # if user_id in ids and user_pw in pws:
    #     return "login"
    # elif user_id in ids and user_pw not in pws:
    #     return "wrong pw"
    # elif user_id not in ids and user_pw in pws:
    #     return "fail"
    if user_id in ids:
        if user_pw in pws:
            return "login"
        else:
            return "wrong pw"
    else:
        return "fail"    
    
'''
문제점 : 같은 회원의 아이디와 비밀번호가 한 쌍으로 일치해야 함
        아이디와 비밀번호 사이의 대응 관계를 놓친 것이 문제임!!
'''

# 나의 풀이를 최대한 유지하면서 수정한 풀이
def solution(id_pw, db):
    ids, pws = map(list, zip(*db))
    user_id, user_pw = id_pw

    if user_id in ids:
        index = ids.index(user_id)

        if user_pw == pws[index]:
            return "login"
        else:
            return "wrong pw"
    else:
        return "fail"

# 수정된 풀이 : 더 직접적인 풀이 -> ids, pws로 분리하지 않고 회원정보를 한 쌍씩 검사가 더 자연스러움
def solution(id_pw, db):
    user_id, user_pw = id_pw

    for db_id, db_pw in db:
        if user_id == db_id:
            if user_pw == db_pw:
                return "login"
            return "wrong pw"

    return "fail"