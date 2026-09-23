# https://school.programmers.co.kr/learn/courses/30/lessons/42862
# 학생을 앞에서부터 확인하면서, 가능하면 왼쪽 학생에게 먼저 빌린다.
def solution(n, lost, reserve):
    students = [i for i in range(1, n+1)]
    
    reserve = set(reserve)
    lost = set(lost)
    
    clothes = {}
    for student in students:
        clothes[student] = 1
        if student in reserve:
            clothes[student] += 1
        if student in lost:
            clothes[student] -= 1
            
    # print(clothes)
    
    for student, clothe in clothes.items():
        if clothe == 0:
            # 앞에 있는 친구거 빌리기
            if student > 1 and clothes[student-1] > 1:
                clothes[student] += 1
                clothes[student-1] -= 1
            # 뒤에 있는 친구거 빌리기
            elif student < n and clothes[student+1] > 1:
                clothes[student] += 1
                clothes[student+1] -= 1
    
    # print(clothes)
    
    answer = 0
    for clothe in clothes.values():
        if clothe:
            answer += 1
            
    return answer