# 문제 똑바로... : discount 배열 길이 고정 아님!
from collections import Counter

def solution(want, number, discount):
    wish_list = {}
    
    for menu, num in zip(want, number):
        wish_list[menu] = num
    
    # print(wish_list)
    # print()
    
    result = 0
    
    # for i in range(len(discount)):
    for i in range(len(discount) - len(want) + 1):
        mart_list = Counter(discount[i:i+10])
        # print(mart_list)
        if wish_list == mart_list:
            result += 1
    
    return result