# 현재 풀이가 과거 풀이보다 안 좋아서 메모
# 과거 풀이
def solution(lottos, win_nums):
    lotto = {
        6: 1,
        5: 2,
        4: 3,
        3: 4,
        2: 5,
        1: 6,
        0: 6
    }
    win_nums = set(win_nums)
    base = 0
    unknown = 0
    for num in lottos:
        if num in win_nums:
            base += 1
        if num == 0:
            unknown += 1
    # print(base, unknown)
    return [lotto[base + unknown], lotto[base]]


# 현재 풀이 -> 틀린건 아님
def solution(lottos, win_nums):
    win_nums = set(win_nums)
    # print(win_nums)
    
    already = 0     # 최소 등수 알 수 있음 -> 최소 등수는 7-already
    for number in lottos:
        if number in win_nums:
            already += 1
            win_nums.remove(number)
    
    minimum = 7 - already       # 6보다 크면 6
    if minimum > 6:
        minimum = 6
    # print('최소등수 : ', minimum)
        
    '''
    0의 개수 : lottos.count(0)
    검사할 남은 개수 : 6 - already
    '''
    # print('0개수 : ', lottos.count(0))
    # print(win_nums)
    # print(min(lottos.count(0), len(win_nums)))
    maximum = minimum - min(lottos.count(0), len(win_nums))
    if maximum < 1:
        maximum = 1
        
    return [maximum, minimum]