'''
한 개 이상의 항의 합으로 이루어진 식을 다항식이라고 합니다. 
다항식을 계산할 때는 동류항끼리 계산해 정리합니다. 덧셈으로 이루어진 다항식 polynomial이 매개변수로 주어질 때, 
동류항끼리 더한 결괏값을 문자열로 return 하도록 solution 함수를 완성해보세요. 
같은 식이라면 가장 짧은 수식을 return 합니다.
'''
# 개짜치는 나의 틀린 풀이
def solution(polynomial):
    polynomial = polynomial.split(' + ')
    poly_x = []
    num = 0
    c = 0
    # print(polynomial)
    for poly in polynomial:
        if 'x' in poly:
            if len(poly) == 1:
                num += 1
            else:
                num += int(poly[0])
        else:
            c += int(poly)    
    # print(str(num) + 'x' + ' + ' + str(c))
    # return str(num) + 'x' + ' + ' + str(c) if c != 0 else str(num) + 'x'
    if num == 0 and c != 0:
        return str(c)
    elif num == 1 and c != 0:
        return 'x' + ' + ' + str(c)
    elif num == 1 and c == 0:
        return 'x'
    elif num not in {0, 1} and c != 0:
        return str(num) + 'x' + ' + ' + str(c)
    elif num not in {0, 1} and c == 0:
        return str(num) + 'x'
    
'''
문제점 : 두 자리 계수를 한 자리만 읽고 있음
'''