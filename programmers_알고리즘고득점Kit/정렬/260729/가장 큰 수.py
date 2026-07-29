'''
https://school.programmers.co.kr/learn/courses/30/lessons/42746
'''
# 틀린 나의 풀이 (점수 : 66.7 / 100.0)
def solution(numbers):
    str_nums = list(map(str, numbers))
    # sorted_nums = sorted(str_nums, key = lambda x: x[0], reverse = True)
    # print(sorted_nums)
    temps = [[] for _ in range(10)]
    i = 9
    while i >= 0:
        for num in str_nums:
            if num.startswith(str(i)):
                # temp.append(num)
                temps[9-i].append(num)
        i -= 1
    # print(temps)
    answer = []
    for temp in temps:
        if len(temp):
            if len(temp) > 1:
                for i in range(len(temp)):
                    for j in range(i + 1, len(temp)):
                        a = temp[i]
                        b = temp[j]

                        if a + b > b + a:
                            # print(a, "가", b, "보다 앞")
                            pass
                        else:
                            # print(b, "가", a, "보다 앞")
                            temp[i] = b
                            temp[j] = a
            answer.append(''.join(temp))

    return ''.join(answer)

# 수정된 풀이
'''
이어 붙인 결과의 크기를 비교한다
→ a+b와 b+a를 비교해야 한다
→ Python key 정렬은 원소 하나의 값만 반환한다
→ 제한된 최대 자릿수만큼 문자열을 반복해 비교 기준을 만든다
'''
from functools import cmp_to_key

def solution(numbers):
    str_nums = list(map(str, numbers))

    temps = [[] for _ in range(10)]

    i = 9
    while i >= 0:
        for num in str_nums:
            if num.startswith(str(i)):
                temps[9 - i].append(num)
        i -= 1

    def compare(a, b):
        if a + b > b + a:
            return -1
        elif a + b < b + a:
            return 1
        else:
            return 0

    answer = []

    for temp in temps:
        if len(temp):
            temp.sort(key=cmp_to_key(compare))
            answer.append(''.join(temp))

    result = ''.join(answer)

    if result[0] == '0':
        return '0'

    return result