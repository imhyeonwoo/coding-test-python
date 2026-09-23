from itertools import product

def solution(numbers, target):
    plus_minus = [(i, -i) for i in numbers]
    possibles = list(product(*plus_minus))
    sums = list(map(sum, possibles))
    
    return sums.count(target)