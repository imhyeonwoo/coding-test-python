'''
https://school.programmers.co.kr/learn/courses/30/lessons/42578
'''
def solution(clothes):
    '''
    종류별 의상 개수를 해시로 센다.
    각 종류마다 '착용하지 않음'을 포함해 경우의 수를 곱한다.
    마지막에 아무것도 착용하지 않은 경우 1개를 제외한다.
    '''
    answer = 1
    count = {}
    
    for _, kind in clothes:
        count[kind] = count.get(kind, 0) + 1
    # print(count)
    for num in count.values():
        answer *= (num + 1)
    return answer - 1

'''
============== <얻어가야할 점들> ==============

===== 1. dict.get()으로 빈도수를 셀 수 있다. =====
count[kind] = count.get(kind, 0) + 1

<=>
if kind in count:
    count[kind] += 1
else:
    count[kind] = 1

    
===== 2. 사용하지 않는 값은 _로 받을 수 있다. =====
for _, kind in clothes:

-> "이 값은 받아야 하지만 사용하지 않겠다"는 의미


===== 3. 각 종류에는 선택하지 않음도 하나의 경우다. =====
종류별 의상이 num개이면 가능한 상태는 num개가 아니라 (num + 1)개

예를 들어 모자가 2개라면:

첫 번째 모자 착용
두 번째 모자 착용
모자 미착용
'''