'''
https://school.programmers.co.kr/learn/courses/30/lessons/258712
중요한 한 가지를 고려하지 못함...
'''
# 나의 풀이
def solution(friends, gifts):
    n = len(friends)
    id_to_index = {
        user_id: index for index, user_id in enumerate(friends)
    }
    print(id_to_index)
    
    # ========= 선물 주고받는 내역 =========
    gift_table = [[0]*n for _ in range(n)]
    for gift in gifts:
        give, given = gift.split()
        give_index, given_index = id_to_index[give], id_to_index[given]
        gift_table[give_index][given_index] += 1
    print(gift_table)
    
    # ========= 선물 지수 =========
    point = []
    for i in range(n):
        give_point = sum(gift_table[i])
        given_point = 0
        for j in range(n):
            if gift_table[j][i]:
                given_point += gift_table[j][i]
        point.append(give_point - given_point)
    print(point)
    
    # ========= 핵심 =========
    future_gift = [0] * n
    for i in range(n):
        for j in range(n):
            if gift_table[i][j]:    # 두 사람이 선물을 주고받은 기록이 있다면 (i -> j)
                # 더 많은 선물을 준 사람이 다음 달에 선물을 하나 받습니다.
                if gift_table[i][j] > gift_table[j][i]:
                    future_gift[i] += 1
                elif gift_table[i][j] < gift_table[j][i]:
                    future_gift[j] += 1
                else:   # 두 사람이 주고받은 수가 같다면
                    if point[i] > point[j]:
                        future_gift[i] += 1
                    elif point[i] < point[j]:
                        future_gift[j] += 1
    
    return max(future_gift)


# 수정된 풀이
'''
핵심 수정 방향은 각 친구 쌍을 정확히 한 번만 비교하면서, 선물 기록이 0 대 0인 경우도 포함하는 것
# ========= 핵심 ========= 부분만 수정하면 됨
'''
# ========= 핵심 =========
future_gift = [0] * n

for i in range(n):
    for j in range(i + 1, n):   # 각 친구 쌍을 한 번만 비교
        i_to_j = gift_table[i][j]
        j_to_i = gift_table[j][i]

        # 두 사람이 주고받은 선물 개수가 다른 경우
        if i_to_j > j_to_i:
            future_gift[i] += 1
        elif i_to_j < j_to_i:
            future_gift[j] += 1

        # 주고받은 선물 개수가 같은 경우
        else:
            if point[i] > point[j]:
                future_gift[i] += 1
            elif point[i] < point[j]:
                future_gift[j] += 1

return max(future_gift)