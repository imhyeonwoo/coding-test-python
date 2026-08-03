'''
https://school.programmers.co.kr/learn/courses/30/lessons/131701
맞추긴 했지만 배열을 연장해서 풀어 매우 비효율적
'''
# 나의 풀이 : O(n³)
def solution(elements):
    extended = elements * 2
    length = len(elements)
    sum_set = set()
    
    for i in range(1, length+1):
        for j in range(length):
            # temp = sum(extended[j:j+i])
            sum_set.add(sum(extended[j:j+i]))
    # print(len(sum_set))
    return len(sum_set)

# 개선 풀이 : O(n²)
def solution(elements):
    length = len(elements)
    sum_set = set()
    '''
    7 9 1 1 4
    현재 index가 length를 벗어나는거 잘 처리
    '''
    for start in range(length):         # start는 부분 수열의 시작 위치
        total = 0
        for i in range(length):         # i는 시작 위치에서 몇 칸 떨어진 원소를 더할지를 의미
            index = (start + i) % length
            total += elements[index]
            sum_set.add(total)
    
    return len(sum_set)