# 틀린 풀이
def solution(n, lost, reserve):
    students = [1] * n
    lost = set(lost)
    reserve = set(reserve)
    
    for i in range(1, n+1):
        if i in lost:
            students[i-1] -= 1
        elif i in reserve:          # 문제되는 부분 -> 
            students[i-1] += 1
            
    # 앞에 애한테 빌리기
    for i in range(1, n):
        # 도둑 맞은 애
        if students[i] == 0:
            # 앞에 애가 2개 있으면 빌리기
            if students[i-1] == 2:
                students[i] += 1
                students[i-1] -= 1
    
    # 뒤에 애한테 빌릭
    for i in range(n-1):
        if students[i] == 0:
            if students[i+1] == 2:
                students[i] += 1
                students[i+1] -= 1
    
    return n - students.count(0)

# 수정 풀이
def solution(n, lost, reserve):
    students = [1] * n
    lost = set(lost)
    reserve = set(reserve)
    
    # initialization
    for i in range(1, n+1):
        if i in lost:
            students[i-1] -= 1
        if i in reserve:
            students[i-1] += 1
            
    # 도난 당했으면 -> 앞에 학생한테 먼 보기 -> 안되면 뒤에 학생 보기
    for i in range(n):
        if students[i] == 0:
            # 앞에 학생 관찰
            if i-1 >= 0 and students[i-1] == 2:
                students[i] += 1
                students[i-1] -= 1
            # 뒤에 학생 관찰
            elif i+1 < n and students[i+1] == 2:
                students[i] += 1
                students[i+1] -=1
                
    return n - students.count(0)