'''
https://school.programmers.co.kr/learn/courses/30/lessons/67256
'''
# 잘못 푼 나의 풀이 1
def solution(numbers, hand):
    only_left = {1, 4, 7}
    only_right = {3, 6, 9}
    key_pad = [[1,4,7,-1], [2, 5, 8, 0], [3, 6, 9, -1]]
    
    # print(numbers)
    
    current_left = key_pad[0][3]
    current_right = key_pad[2][3]
    answer = []
    for num in numbers:
        print(f"현재 왼손:{current_left}, 현재 오른손:{current_right}")
        print(num)
        if num in only_left:
            answer.append("L")
            current_left = key_pad[0][key_pad[0].index(num)]
        elif num in only_right:
            answer.append("R")
            current_right = key_pad[2][key_pad[2].index(num)]
        else:
            # 왼손 더 가까운 경우
            if abs(num - current_left) < abs(num - current_right):
                answer.append("L")
                current_left = key_pad[1][key_pad[1].index(num)]
            # 오른손 더 가까운 경우
            elif abs(num - current_left) > abs(num - current_right):
                answer.append("R")
                current_right = key_pad[1][key_pad[1].index(num)]
            # 왼손, 오른손 거리 같은 경우 -> hand 매개변수 사용
            else:
                if hand == "left":
                    answer.append("L")
                    current_left = key_pad[1][key_pad[1].index(num)]
                else:
                    answer.append("R")
                    current_right = key_pad[1][key_pad[1].index(num)]
    print(answer)
'''
잘못한 점:
좌표로 풀어야하는데 키패드의 숫자로 거리 차이를 구함(ㅄ...)
'''
# 수정했지만 틀린 풀이(점수 : 60.0/100.0)
coordinates = {
        1: (0, 3), 2: (1, 3), 3: (2, 3),
        4: (0, 2), 5: (1, 2), 6: (2, 2),
        7: (0, 1), 8: (1, 1), 9: (2, 1),
        "*": (0, 0), 0: (1, 0), "#": (2, 0)
    }

def calc_distance(a, b):
    x1, y1 = coordinates[a]
    x2, y2 = coordinates[b]
    return (x1-x2)*(x1-x2) + (y1-y2)*(y1-y2)
    
def solution(numbers, hand):
    only_left = {1, 4, 7}
    only_right = {3, 6, 9}
    
    current_left = "*"
    current_right = "#"
    
    answer = []
    for num in numbers:
        if num in only_left:
            answer.append("L")
            current_left = num
        elif num in only_right:
            answer.append("R")
            current_right = num
        else:
            left_dist = calc_distance(current_left, num)
            right_dist = calc_distance(current_right, num)
            # 왼손 더 가까운 경우
            if left_dist < right_dist:
                answer.append("L")
                current_left = num
            # 오른손 더 가까운 경우
            elif left_dist > right_dist:
                answer.append("R")
                current_right = num
            # 왼손, 오른손 거리 같은 경우
            else:
                if hand == "left":
                    answer.append("L")
                    current_left = num
                else:
                    answer.append("R")
                    current_right = num
    return "".join(answer)

# 최종 수정 풀이 : 필요한 거리는 맨해튼 거리(Manhattan Distance)
'''
맨해튼 거리 : |x1 - x2| + |y1 - y2|
좌표에서는 이동 방향이 중요한 게 아니라 몇 칸 움직였는지가 중요하기 때문
'''
def calc_distance(a, b):
    x1, y1 = coordinates[a]
    x2, y2 = coordinates[b]
    return abs(x1 - x2) + abs(y1 - y2)

'''
상하좌우 이동 → abs(dx) + abs(dy) → 맨해튼 거리
직선으로 바로 이동 가능 → sqrt(dx² + dy²) → 유클리드 거리
지금 코드처럼 dx² + dy² → 유클리드 거리 비교할 때 sqrt()를 생략하는 기법
'''