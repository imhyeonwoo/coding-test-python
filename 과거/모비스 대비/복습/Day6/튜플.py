# 나의 풀이
def solution(s):
    # print(s[2:-2])
    # print(s[2:-2].split("},{"))
    groups = s[2:-2].split("},{")
    groups.sort(key = len)
    # print(groups)
    
    result = []
    
    for group in groups:
        group = group.split(',')
        for ch in group:
            if ch not in result:
                result.append(ch)
    
    answer = list(map(int, result))
    
    return answer

# 개선 풀이
def solution(s):
    groups = s[2:-2].split("},{")
    groups = [
        list(map(int, group.split(","))) for group in groups
    ]
    groups.sort(key=len)

    answer = []
    seen = set()

    for group in groups:
        for num in group:
            if num not in seen:
                seen.add(num)
                answer.append(num)

    return answer