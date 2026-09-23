# 런타임 에러 난 첫 코드 : 점수 73.7 / 100.0
from collections import Counter

def solution(X, Y):
    x_count = Counter(X)
    y_count = Counter(Y)
    x_set = set(X)
    y_set = set(Y)
    boths = x_set & y_set
    
    # 짝꿍 없는 경우
    if not boths:
        return "-1"
    
    # 짝꿍 있는 경우
    temp = []
    for both in boths:
        for _ in range(min(x_count[both], y_count[both])):
            temp.append(both)
    
    # print(temp)
    temp.sort(reverse = True)
    temp = int(''.join(temp))
    
    return str(temp)



# 개선 코드
from collections import Counter

def solution(X, Y):
    x_count = Counter(X)
    y_count = Counter(Y)
    x_set = set(X)
    y_set = set(Y)
    boths = x_set & y_set
    
    # 짝꿍 없는 경우
    if not boths:
        return "-1"
    
    # 짝꿍 있는 경우
    temp = []
    for both in boths:
        for _ in range(min(x_count[both], y_count[both])):
            temp.append(both)
    
    temp.sort(reverse = True)
    # print(temp)
    
    # 공통 숫자가 0밖에 없는 경우
    if temp[0] == '0':
        return "0"
    
    return ''.join(temp)


# ======================== 최종 개선 코드 ========================
from collections import Counter

def solution(X, Y):
    x_count = Counter(X)
    y_count = Counter(Y)
    
    temp = []
    
    for number in '9876543210':
        count = min(x_count[number], y_count[number])
        
        if count > 0:
            temp.append(number * count)
    
    # 공통 숫자가 하나도 없는 경우
    if not temp:
        return "-1"
    
    answer = ''.join(temp)
    
    # 공통 숫자가 0밖에 없는 경우
    if answer[0] == '0':
        return "0"
    
    return answer