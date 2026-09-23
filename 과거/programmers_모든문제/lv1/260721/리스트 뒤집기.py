'''
파이썬에서 리스트를 뒤집는 대표 방법은 3가지
'''
# ====== 1. list.reverse() : 원본 리스트 자체를 뒤집음 ======
a = [1, 2, 3, 4]

a.reverse() # 반환값이 None

print(a)    # [4, 3, 2, 1]


# ====== 2. 슬라이싱 [::-1] ======
a = [1, 2, 3, 4]

reversed_a = a[::-1]

print(a)           # [1, 2, 3, 4]
print(reversed_a)  # [4, 3, 2, 1]


# ====== 3. reversed() ======
a = [1, 2, 3, 4]

result = reversed(a)

print(result)
# <list_reverseiterator object ...>
# 리스트가 필요하면
result = list(reversed(a))