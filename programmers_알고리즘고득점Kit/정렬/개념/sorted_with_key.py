# =================== 기본 정렬 ===================
numbers = [3, 1, 2, 4]
result = sorted(numbers)
print(result)

# =================== key 정렬 ===================
# 문자열 길이 기준 정렬
words = ["apple", "hi", "banana", "cat"]
print(sorted(words))        # 각 문자열 왼쪽부터, 사전순으로
                            # ['apple', 'banana', 'cat', 'hi']
print(sorted(words, key = len)) # 각 문자열을 길이 순으로 정렬
                                # ['hi', 'cat', 'apple', 'banana']

# 튜플의 특정 값 기준
arr = [(3, 5), (1, 7), (2, 4)]
print(sorted(arr))      # 기본적으로 첫번째 값 기준으로 정렬
print(sorted(arr, key = lambda x: x[0]))    # [(1, 7), (2, 4), (3, 5)]
print(sorted(arr, key = lambda x: x[1]))    # [(2, 4), (3, 5), (1, 7)]

# 딕셔너리 리스트 정렬
students = [
    {"name": "철수", "score": 80},
    {"name": "영희", "score": 95},
    {"name": "민수", "score": 70}
]

result = sorted(students, key=lambda x: x["score"])

print(result)

# 그냥 하면??
students = [
    {"name": "철수", "score": 80},
    {"name": "영희", "score": 95},
    {"name": "민수", "score": 70}
]

# print(sorted(students))   # TypeError: '<' not supported between instances of 'dict' and 'dict'
                            # 원소끼리 크기를 비교해야 하는데, 누가 더 작은지 기본 기준이 없기 때문