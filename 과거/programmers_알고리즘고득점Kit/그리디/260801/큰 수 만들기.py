'''
https://school.programmers.co.kr/learn/courses/30/lessons/42883
'''
# 틀린 나의 풀이
from itertools import combinations

def solution(number, k):
    num_list = list(number)
    n = len(number)
    '''
    n개 중 n-k 개 선택해야함
    0 1 2 3 ... n-k-1 n-k ... n-2 n-1
    첫번째거는 [:n-k] 내에서 골라야함
    두번째거는 
    
    7개 중 4개 선택해야함 (n=7, k=3)
    ['1', '2', '3', '1', '2', '3', '4']
      0    1    2    3    4    5    6
    첫번째거는 [0:7-3]에서 (max,index) = (3,2)    (n-k, max, i1)  4인 이유는 최소 3개는 뒤에 있어야
    두번째거는 [i1+1:7-2]에서 (max,index) = (2,4)                           최소 2개는 뒤에 있어야
    세번째거는 [i2+1:7-1]에서 (max,index) = (3,5)
    '''
    i = 0
    while k > 0:
        selected_list = num_list[i:n-k+1]
        max_num = max(selected_list)
        max_index = num_list.index(max_num)
        # print(selected_list, i, n-k, max_index)
        print(f"{selected_list}, 범위:{i}~{n-k+1}, max_index:{max_index}, k:{k}")
        i = max_index + 1
        k -= 1


# 수정 풀이 : 시간 초과
def solution(number, k):
    num_list = list(number)
    n = len(number)

    answer = []
    i = 0

    remain = n - k  # 앞으로 선택해야 하는 숫자 개수

    while remain > 0:
        # 현재 숫자를 고른 뒤에도 remain - 1개를 고를 수 있어야 함
        end = n - remain + 1

        selected_list = num_list[i:end]

        max_num = max(selected_list)

        # selected_list 내부 인덱스 -> 원본 num_list 인덱스로 변환
        relative_index = selected_list.index(max_num)
        max_index = i + relative_index

        answer.append(max_num)

        # print(
        #     f"후보:{selected_list}, "
        #     f"범위:{i}~{end - 1}, "
        #     f"선택:{max_num}, "
        #     f"원본 인덱스:{max_index}"
        # )

        i = max_index + 1
        remain -= 1

    return ''.join(answer)

# 정석 풀이 : stack 사용
def solution(number, k):
    stack = []

    for num in number:
        while stack and k > 0 and stack[-1] < num:
            stack.pop()
            k -= 1

        stack.append(num)

    # 끝까지 갔는데 k가 남은 경우 뒤에서 제거
    if k > 0:
        stack = stack[:-k]

    return ''.join(stack)