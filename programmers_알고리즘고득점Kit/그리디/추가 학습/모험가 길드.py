'''
문제 4. 모험가 길드
문제 설명

한 마을에 모험가 n명이 있습니다.

각 모험가는 자신의 공포도를 가지고 있습니다. 
공포도가 x인 모험가는 반드시 x명 이상으로 구성된 그룹에 포함되어야 모험을 떠날 수 있습니다.

예를 들어 공포도가 3인 모험가는 자신을 포함하여 최소 3명으로 구성된 그룹에 들어가야 합니다.

모든 모험가가 반드시 모험을 떠날 필요는 없습니다. 
각 모험가는 최대 하나의 그룹에만 포함될 수 있습니다.

만들 수 있는 모험가 그룹 수의 최댓값을 반환하도록 solution 함수를 완성하세요.

제한사항
1 ≤ n ≤ 100,000
fear의 길이는 n입니다.
각 모험가의 공포도는 1 이상 n 이하입니다.
그룹에 포함되지 않는 모험가가 있어도 됩니다.
입출력 예
n	     fear	        result
5	[2, 3, 1, 2, 2]	      2
4	[1, 1, 1, 1]	      4
3	[3, 3, 3]	          1
5	[5, 5, 5, 5, 5]	      1
'''
# ================================= 틀린 나의 풀이 =================================
from collections import deque
# n = 5
# fear = [2, 3, 1, 2, 2]
n = 4
fear = [1, 1, 1, 1]
deque_fear = deque(sorted(fear, reverse = True))

count = 0
while deque_fear:
    x = deque.popleft(deque_fear)
    for i in range(x-1):
        deque.popleft(deque_fear)
    count += 1
print(count)

# ================================= 수정된 풀이 =================================
fear = [2, 3, 1, 2, 2]
fear.sort()

group_count = 0
current_people = 0

for x in fear:
    current_people += 1

    if current_people >= x:
        group_count += 1
        current_people = 0

print(group_count)
'''
오름차순 정렬 후 공포다가 가장 낮은 모험가부터 확인
현재 그룹에 포함된 모험가의 수가 현재 확인하고 있는 공포도 보다 크거나 같다면 이를 그룹으로 설정
'''