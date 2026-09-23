# *(asterisk) 연산자
# : 집합 형태의 자료형을 unpacking 또는 packing할 때 사용
arr = [1, 2, 3, 4, 5]
print(*arr)

*x, = 1, 2, 3, 4
print(x)

dots = [[1, 1],[2, 1],[2, 2],[1, 2]]
print(list(zip(*dots)))                 # [(1, 2, 2, 1), (1, 1, 2, 2)]

# 함수 인자로...
def add(a, b):
    return a + b

numbers = [10, 20]
print(add(*numbers))    # print(add(10, 20))과 동일