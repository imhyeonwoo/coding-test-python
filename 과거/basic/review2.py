# ========== 튜플(tuple) 자료형 ==========
# 리스트와 유사, 한 번 선언되면 변경 불가
# 서로 다른 성질의 데이터를 묶어서 관리하는 경우
a = (1, 2, 3, 4, 5, 6, 7)
print(a[3])
print(a[:4])
# a[5] = 100    # 불가능

# ========== 사전(dictionary) 자료형 ==========
# (key, value)  # key는 변경 불가능한 자료형    # key로 value를 찾는 자료형
data = dict()   # dictionary 객체 생성
data['사과'] = 'Apple'
data['바나나'] = 'Banana'
data['코코넛'] = 'Coconut'
print(data)

d = {
    'Alex':87,
    'Kyle':98,
    'Bob':100
}
print(d)

key_list = list(d.keys())
print(f"key list : {key_list}")
value_list = list(d.values())
print(f"value list : {value_list}")

for i in d:         # 사전 자료형 그냥 순회하면 기본적으로 key 나옴
    print(i)
    
# value 출력하기
for key in d:       # for key in key_list: 도 가능
    print(d[key])

# key, value 같이 출력 : items() 사용
for key, value in d.items():
    print(key, value)

# ========== 집합 자료형 ==========
# 중복 허용x, 순서x, {} 사용
# 데이터가 존재하는지 여부를 검사할 때 매우 효과적
# 데이터 조회 및 수정 : O(1)
data = set([1, 1, 2, 3, 4, 4, 5])
print(data)     # 중복 허용 안되므로 중복 원소 제거되어서 출력됨 : {1, 2, 3, 4, 5}

# 연산
a = {1, 2, 3, 4, 5}
b = {3, 4, 5, 6}

# add : 새로운 원소 추가
b.add(7)
print(b)
# update : 새로운 원소 여러 개 추가
b.update([7, 8])
# b.update({7, 8})
print(b)
# remove : 특정한 값 제거
b.remove(3)
print(b)

# 합집합 : |
print(f"합집합 : {a | b}")
# 교집합 : &
print(f"교집합 : {a & b}")
# 차집합 : -
print(f"차집합 : {a - b}")

# ========== 표준 입력 방법 ==========
# 데이터 개수 n 입력받기
n = int(input())
print(f"n = {n}")

# 공백 기준으로 데이터 구분하여 입력받기
data = list(map(int, input().split()))  # input() 입력 받기 -> split() 공백 기준 구분 -> int 정수 변환 -> list로 변환
print(data)
data.sort()
print(data)
data.sort(reverse = True)
print(data)

# input()으로 받는 입력은 항상 문자열 str -> 따라서 변환 필요
# 문자열 입력
s = input()
# 정수 입력
i = int(input())
# 실수 입력
f = float(input())
# 정수 2개 입력 받기
a, b = map(int, input().split())
# 정수 리스트 입력 받기
arr = list(map(int, input().split()))
# EX) 3개의 데이터가 공백 기준으로 입력된다?
m, n, k = map(int, input().split())
print(f"m = {m}, n = {n}, k = {k}")

# 입력 최대한 빨리 받기 : sys.stdin.readline() 사용
# 입력 후 Enter가 문자열로 인식되는거 방지 : .rstrip() 사용
import sys  # 원래는 파일 제일 위에서 import하는게 바람직
# data = sys.stdin.readline().rstrip()
# print(data)
input = sys.stdin.readline
data = input.rstrip()
print(data)