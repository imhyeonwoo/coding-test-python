'''
https://school.programmers.co.kr/learn/courses/30/lessons/131128
'''
# 시간 초과한 나의 풀이
def solution(X, Y):
    pair = []
    list_x = list(X)
    list_y = list(Y)
    
    for i in list_x:
        if i in list_y:
            pair.append(i)
            list_y.remove(i)
            
    if pair:
        result = "".join(sorted(pair, reverse = True))
        if int(result) == 0:
            return "0"
        return result
    else:
        return "-1"

'''
리스트의 in과 remove()는 선형 시간이다
'''

# 수정된 풀이
def solution(X, Y):
    count_x = [0] * 10  # 숫자 위치를 저장하는 대신 숫자별 등장 횟수를 저장
    count_y = [0] * 10

    for ch in X:
        count_x[int(ch)] += 1

    for ch in Y:
        count_y[int(ch)] += 1

    pair = []

    for num in range(9, -1, -1):
        common = min(count_x[num], count_y[num])

        if common > 0:
            pair.append(str(num) * common)

    if not pair:
        return "-1"

    result = "".join(pair)

    if result[0] == "0":
        return "0"

    return result