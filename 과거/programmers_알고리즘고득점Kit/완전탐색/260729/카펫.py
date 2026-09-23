'''
https://school.programmers.co.kr/learn/courses/30/lessons/42842
'''
# 아주 아쉽게 틀린 나의 풀이 (점수 : 92.3 / 100.0)
def get_factor(n):
    answer = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            answer.append(i)
    return answer

def solution(brown, yellow):
    total = brown + yellow
    outside = get_factor(total)
    inside = get_factor(yellow)
    
    if 1 in outside:
        del outside[0]
    # print(outside, inside)
    
    for out_len in outside:
        a = max(out_len, total // out_len)    # 가로
        b = total // a                      # 세로
        for in_len in inside:
            x = max(in_len, yellow // in_len)
            y = yellow // x
            if a - 2 >= x and b - 2 >= y:
                answer = [a, b]
    
    return answer

# ==================== 수정된 풀이 ====================
def get_factor(n):
    answer = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            answer.append(i)
    return answer

def solution(brown, yellow):
    total = brown + yellow
    outside = get_factor(total)
    inside = get_factor(yellow)
    
    # if 1 in outside:
    #     # del outside[0]
    #     outside.remove(1)
    # # print(outside, inside)
    
    for out_len in outside:
        a = max(out_len, total // out_len)    # 가로
        b = total // a                      # 세로
        for in_len in inside:
            x = max(in_len, yellow // in_len)
            y = yellow // x
            if a - 2 == x and b - 2 == y:       # 노란색 영역 주위에 빈 공간이 있으면 안됨!!
                # answer = [a, b]
                return [a, b]
    
    # return answer

# ==================== 좀 더 Pythonic하게 ====================
def get_factor(n):
    # 약수 쌍 중 작은 값을 저장
    answer = []

    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            answer.append(i)

    return answer


def solution(brown, yellow):
    total = brown + yellow

    outside = get_factor(total)
    inside = get_factor(yellow)

    for out_len in outside:
        a = max(out_len, total // out_len)  # 전체 가로
        b = min(out_len, total // out_len)  # 전체 세로

        for in_len in inside:
            x = max(in_len, yellow // in_len)  # 노란색 가로
            y = min(in_len, yellow // in_len)  # 노란색 세로

            if a - 2 == x and b - 2 == y:
                return [a, b]