# Counter는 각 값이 몇 번 등장했는지 세어주는 자료구조
from collections import Counter     # 빈도수 계산에 특화된 "딕셔너리"

arr = ["a", "b", "a", "c", "a"]
count = Counter(arr)
print(count)

# ===== 값 조회 =====
print(count["a"])
print(count["d"])   # 없는 key 조회 시 0 출력

# ===== 문자열도 바로 조회 가능 =====
count = Counter("abaacdd")
print(count)

# ===== 가장 많이 등장한 값 찾기 : most_commom() =====
count = Counter(["a", "b", "a", "c", "a", "b"])
print(count.most_common())  # 등장 횟수 많이 나타난 순서대로 출력 : 리스트로 출력
print(count.most_common(1)) # 가장 많이 등장한 하나만 출력

char, frequency = count.most_common(1)[0]
# char, frequency = *(count.most_common(1))     # 안됨!! 곱게 위의 방식 사용
print(char)
print(frequency)