# ===== 집합 선언 =====
s = set()
# s = {}    ->    이건 딕셔너리 선언이므로 착각 금지
s = {1, 2, 3}

# ===== 리스트 -> 집합 =====
arr = [1, 1, 2, 3, 3]
print(arr)
print(set(arr))
unique_count = list(set(arr))
print(unique_count)

# ===== 값 추가 =====
s = set()
s.add(1)
s.add(3)
print(s)

# ===== 값 제거 =====
s = {1, 2, 3, 4}
print(s)
s.remove(2)
# s.remove(100)     # 없는 값 remove하면 Error
s.discard(100)      # 값 없어도 Error 안 남
print(s)

# ===== 값 존재 여부 확인 : O(1)인게 장점 =====
s = {10, 20, 30}
print(10 in s)

# ===== 순회 =====
s = {1, 2, 3}
for x in s:
    print(x)
# print(s[0])   # 인덱스로 접근 불가

# ===== 집합 연산 =====
a = {1, 2, 3}
b = {3, 4, 5}
# 1. 합집합
print(a | b)
print(a.union(b))
# 2. 교집합
print(a & b)
print(a.intersection(b))
# 3. 차집합
print(a - b)
print(b - a)
# 4. 대칭차집합 : 한쪽에만 있는 값들의 집합
print(a ^ b)

# 5. 부분집합 확인
a = {1, 2}
b = {1, 2, 3}
print(a <= b)
print(a.issubset(b))