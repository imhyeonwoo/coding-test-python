# ========== 지수 표현 : e, E 사용 ==========
print(1e9)  # 1 * 10^9
print(75.25e1)  # 75.24 * 10^1
print(39.53e-3) # 39.53 * 10^(-3)

# ========== round() 함수 : 실수 자료형 이슈(부동소수점?) 해결 용도 ==========
a = 0.3 + 0.6
print(a)
if a == 0.9:
    print("True")
else:
    print("False")

a = 0.3 + 0.6
print(round(a, 4))
print(f"{a:.2f}")   # f-string으로 {값:출력형식}

# ========== 연산자 ==========
# / 연산자 : C는 정수 반환하지만 Python은 실수 반환
print(4 / 2)
print(3 / 2)
# % 연산자 : 나머지 연산자
print(5 % 3)
# 몫 연산자
print(19 // 3)
# 거듭제곱 연산자
print(3**2)

# ========== 리스트 자료형 : 배열 + 연결 리스트 느낌 ==========
a = [1, 2, 3, 4, 5, 6]
print(a)

# 리스트 초기화 : 크기가 n인 리스트를 모든 원소를 0으로 초기화하는 방법
n = 10
b = [0] * n
print(b)

# 인덱싱 : 리스트의 특정 원소에 접근하기
print(a[3])     # 인덱스 3인 원소에 접근 : 즉, 4번째 원소인 4
print(a[-1])    # 뒤에서 1번째 원소 접근해서 print하기
print(a[-2])

# 슬라이싱 : 연속적인 위치를 갖는 원소들을 가져올 때
print(a[1:4])   # 1번 index ~ (4-1)번 index

# 리스트 comprehension : 대괄호 안에 조건문/반복문 사용해서 리스트 초기화
array = [i for i in range(10)]  # 0에서 9까지
print(array)

array = [i for i in range(10) if i % 2 != 0]
print(array)

array = [i**2 for i in range(10)]   # i가 0에서 9까지 증가하면서 i**2를 원소를 갖는 리스트
print(array)

array = []
for i in range(20):
    if i % 2 == 0:
        array.append(i)
print(array)

# 2차원 리스트 : n x m 리스트
n = 4
m = 3
array = [[0]*m for _ in range(n)]
print(array)

array[1][1] = 5
print(array)

for i in range(n):
    for j in range(m):
        print(array[i][j], end = " ")
    print()

# ========== 리스트 관련 내장 함수 ==========
array = [3, 4, 2, 0, 1]
print(array)

# append
array.append(6)
print(array)

# sort
array.sort()    # 기본적으로 오름차순(소->대)
print(array)

array.sort(reverse = True)  # 내림차순
print(array)

# reverse : 리스트 원소 뒤집기
array.reverse()
print(array)

# insert : 특접 위치에 삽입
array.insert(5, 5)
print(array)

# count : 리스트 내에 특정한 값의 개수 카운팅
array = [1, 2, 3, 4, 5, 5, 6, 6, 6]
print(array)
print(array.count(5))
print(f"array에서 6의 개수 : {array.count(6)}")

# remove : 특정한 값 가지는 원소 "하나" 제거
array.remove(6)
print(array)
print(f"array에서 6의 개수 : {array.count(6)}")
print("다 제거하고 싶다면?")
array = [x for x in array if x != 6]
print(array)
print(f"array에서 6의 개수 : {array.count(6)}")

array = [1, 2, 3, 4, 5, 5, 6, 6, 6]
print(array)
remove_set = {5, 6}     # (참고)집합 자료형 : 존재 여부 검사 시 주로 사용됨
array = [i for i in array if i not in remove_set]   # i는 i인데 array 안에 있고 remove_set 안에 없는거
print(array)

array = [1, 2, 3, 4, 5, 5, 6, 6, 6]
array = [i for i in array if i != 5 and i != 6]
print(array)