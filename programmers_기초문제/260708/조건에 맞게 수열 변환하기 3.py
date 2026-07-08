'''
정수 배열 arr와 자연수 k가 주어집니다.
만약 k가 홀수라면 arr의 모든 원소에 k를 곱하고, k가 짝수라면 arr의 모든 원소에 k를 더합니다.
이러한 변환을 마친 후의 arr를 return 하는 solution 함수를 완성해 주세요.
'''

'''
map, lambda 표현식에 익숙해지자!!!
list comprehension에 익숙해지자!!!
'''
# 기존
def solution(arr, k):
    if k % 2 == 1:
        for i in range(len(arr)): 
            arr[i] *= k
    else:
        for i in range(len(arr)): 
            arr[i] += k
    return arr

# 개선1 : map, lambda
    # map(적용할 함수, 적용할 대상)
    # map(함수, 리스트) => 리스트의 원소를 하나씩 꺼내서 함수에 넣는다 => 암기하자!!!

def solution(arr, k):
    if k % 2 == 1:
        return list(map(lambda x: x*k, arr))
    else:
        return list(map(lambda x: x+k, arr))
    
# 개선2 : 리스트 컴프리헨션
def solution(arr, k):
    return [x * k if k % 2 == 1 else x + k for x in arr]

#아니면
def solution(arr, k):
    if k % 2 == 1:
        return [x * k for x in arr]
    else:
        return [x + k for x in arr]