'''
%는 값이 일정한 개수 안에서 반복될 때 자주 사용됨
- 다음_위치 = (현재_위치 + 이동량) % 전체_개수
'''
# ====== Ex1. 시저 암호 ======
# (https://school.programmers.co.kr/learn/courses/30/lessons/12926)
index = 25   # z
n = 1

new_index = (index + n) % 26
print(new_index)

index = 24   # y
n = 4

new_index = (24 + 4) % 26
print(new_index)

# ====== Ex2. 요일 계산 ======
days = ["월", "화", "수", "목", "금", "토", "일"]
today = 5       # 토요일
after = 3

result = (today + after) % 7
print(days[result])

# ====== Ex3. 시계 계산 : 현재 시간이 오후 11시이고 4시간 뒤를 구하면 ======
hour = 23
after = 4

new_hour = (hour + after) % 24
print(new_hour)

# ====== Ex4. 원형 배열 ======
players = ["철수", "영희", "민수", "지수"]
current = 0
move = 5

next_index = (current + move) % len(players)
print(players[next_index])

# ====== Ex5. 리스트를 계속 반복해서 읽기 ======
colors = ["red", "green", "blue"]
for i in range(8):
    print(colors[i % len(colors)])