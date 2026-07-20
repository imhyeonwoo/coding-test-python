'''
최빈값은 주어진 값 중에서 가장 자주 나오는 값을 의미합니다. 
정수 배열 array가 매개변수로 주어질 때, 최빈값을 return 하도록 solution 함수를 완성해보세요. 
최빈값이 여러 개면 -1을 return 합니다.
https://school.programmers.co.kr/learn/courses/30/lessons/120812
'''
# 내가 그나마 나아간 풀이
from collections import Counter

def solution(array):
    cnt = Counter(array)
    cnt = dict(cnt)
    keys = [key for key in cnt.keys()]
    vals = [val for val in cnt.values()]
    print(keys)
    print(vals)
    print(keys[vals.index(max(vals))])

''' 최대 등장 횟수를 별도 변수로 저장해보기 '''
# 풀이
from collections import Counter

def solution(array):
    cnt = Counter(array)
    cnt = dict(cnt)
    keys = [key for key in cnt.keys()]
    vals = [val for val in cnt.values()]
    # print(keys[vals.index(max(vals))])
    max_count = vals.count(max(vals))   # vals 안에 max 값 개수 저장
    
    if max_count == 1:
        return keys[vals.index(max(vals))]
    else:
        return -1

# 개선 풀이 : Counter도 딕셔너리처럼 keys(), values()를 사용할 수 있으므로 dict() 변환 불필요
from collections import Counter

def solution(array):
    cnt = Counter(array)

    keys = list(cnt.keys())
    vals = list(cnt.values())

    max_freq = max(vals)
    max_freq_count = vals.count(max_freq)

    if max_freq_count == 1:
        return keys[vals.index(max_freq)]
    else:
        return -1