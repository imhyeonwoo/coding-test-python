from itertools import permutations                      # 순열 구하기
from itertools import combinations                      # 조합 구하기
from itertools import product                           # 중복 순열 구하기
from itertools import combinations_with_replacement     # 중복 조합 구하기

data = ['A', 'B', 'C']  # 데이터 준비

# 순열(permutations)
result = list(permutations(data, 3))
print("순열")
print(result)

# 조합(combinations)
result = list(combinations(data, 2))
print("조합")
print(result)

# 중복 순열
result = list(product(data, repeat = 2))
print("중복 순열")
print(result)

# 중복 조합
result = list(combinations_with_replacement(data, 2))
print("중복 조합")
print(result)