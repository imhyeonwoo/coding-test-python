# ====== 빈 딕셔너리 선언 ======
d = dict()
d = {}

# ====== 여러 기능들 ======
scores = {
    "철수": 90,
    "영희": 80
}
# 1. 값 조회
print(scores["철수"])
# 2. 값 추가
scores["민수"] = 70
print(scores)
# 3. 값 수정
scores["철수"] = 100
print(scores)
# 4. key 존재 여부
print("철수" in scores)
print("길동" in scores)

# ====== get(key), get(key, 기본값) ======
print(scores.get("철수"))
print(scores.get("길동"))   # None
print(scores.get("길동", 0))

# ===== 빈도수 세기 =====
arr = ["a", "b", "c", "a", "b"]

# 방법 1 (간결, 권장)
count = {}
for x in arr:
    count[x] = count.get(x, 0) + 1
print(count)

# 방법 2 : 방법 1과 완전 동일하긴 함
cnt = {}
for x in arr:
    if x in cnt:
        cnt[x] += 1
    else:
        cnt[x] = 1
print(cnt)

# ===== 딕셔너리 순회 =====
scores = {
    "철수": 90,
    "영희": 80,
    "민수": 100
}
# 1. 그냥 순회하면 key
for key in scores:
    print(key, end = " ")
print()
# 2. keys() 사용
for key in scores.keys():
    print(key, end = " ")
print()
# 3. values() 사용
for value in scores.values():
    print(value, end = " ")
print()
# 4. key, value 동시에 순회하고 싶을 때 : items()
for key, value in scores.items():
    print(key, value, end = " ")
print()

# ===== 삭제 =====
scores = {
    "철수": 90,
    "영희": 80,
    "민수": 100
}
print(scores)

# 1. del
del scores["철수"]
print(scores)

# 2. pop
s = scores.pop("영희")
print(s)