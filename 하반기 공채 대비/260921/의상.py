def solution(clothes):
    clothe_dict = {}
    
    for detail, menu in clothes:
        clothe_dict[menu] = clothe_dict.get(menu, 0) + 1
    
    # print(clothe_dict)
    
    '''
    경우의 수
    {'headgear': 2, 'eyewear': 1}
    전체 경우의 수 : (2+1)*(1+1)
    아무것도 안 고르는 경우의 수 : 1
    '''
    
    total_case = 1
    for num in clothe_dict.values():
        total_case *= (num+1)
    
    return total_case - 1