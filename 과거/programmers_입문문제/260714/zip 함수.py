x = [1, 2, 3]
y = [10, 20, 30]
result = zip(x, y)
print(list(result))

names = ["철수", "영희", "민수"]
scores = [80, 90, 70]
for name, score in zip(names, scores):  # 튜플 unpacking
    print(name, score)