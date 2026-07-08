# ========== 함수 ==========
def add(a, b):
    return (a + b)

print(f"5 + 3 = {add(5, 3)}")
print(add(b = 3, a = 5))

# global 키워드
a = 0
def func1():
    a = 5
    a += 1
    print(a)

func1()

def func2():
    global a
    a += 1
    print(a)

func2()

# 전역 리스트의 경우에는 global 필요 없음
arr = [1, 2, 3, 4, 5]

def func3():
    arr.append(0)
    print(arr)

print(arr)
func3()
print(arr)

# 반환값 여러 개 가능
def operator(a, b):
    sum = a + b
    sub = a - b
    mul = a * b
    div = a / b
    return sum ,sub, mul, div

x = 7
y = 3
a, b, c, d = operator(x, y)
print(f"{x}, {y} operation results : {a}, {b}, {c}, {d:.2f}")

# lambda 표현식 : 특정한 기능을 수행하는 함수를 "한 줄에" 작성 가능하게
# lambda 매개변수 : 표현식 의 형태
result = (lambda x, y : x+ y)(7, 3)
print(result)
# lambda가 주로 사용되는 곳 : sort, sorted의 key 옵션
arr = [("Alex", 97), ("Kyle", 96), ("Bob", 100)]    # 튜플 리스트
print(arr)
def my_key(x):
    return x[1]
print(sorted(arr, key = my_key))
arr = [("Alex", 97), ("Kyle", 96), ("Bob", 100)]    # 튜플 리스트
print(sorted(arr, key = lambda x : x[1]))   # 정렬 기준을 함수로

# ========== map() ==========
# 리스트의 원소 하나하나에 함수를 적용시킬 때
# map(함수, 반복 가능한 것)
a, b = map(int, input().split())
print(a, b)

arr = map(lambda x : x**2, [1, 2, 3, 4, 5])
print(arr)      # <map object at 0x00000253757DDFA0> 출력
                # map()은 결과 리스트를 바로 만드는 게 아니라 map 객체를 만듦
                # “계산 결과가 들어 있는 객체의 위치”를 보여주는 것
arr = list(map(lambda x : x**2, [1, 2, 3, 4, 5]))
print(arr)