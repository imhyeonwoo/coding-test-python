from itertools import permutations

def solution(k, dungeons):
    how_many = []
    
    # 던전 개수 최대 8개므로 완전탐색
    for case in permutations(dungeons):
        num = 0
        hp = k
        for dungeon in case:
            need, spend = dungeon
            if hp >= need:
                hp -= spend
                num += 1
            else:
                break
        
        # if num == len(dungeons):
        #     return len(dungeons)
        how_many.append(num)
    
    return max(how_many)