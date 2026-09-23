# a = {1,2,3,4,5}
# b = {3,4,5,6,7}
a = set([1,2,3,4,5])
b = set([3,4,5,6,7])

# 합집합
print(a | b)
# 교집합
print(a & b)
# 차집합
print(a - b)
print(b - a)

data = set([2,3,4,5])
data.add(1)
print(data)