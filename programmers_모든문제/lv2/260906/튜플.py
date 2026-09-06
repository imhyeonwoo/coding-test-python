'''
https://school.programmers.co.kr/learn/courses/30/lessons/64065
'''
def solution(s):
    # print(s[2:-2])
    groups = s[2:-2].split("},{")
    # print(groups)
    # groups.sort(key=len)      # 문자열이라 의미 X
    
    for i in range(len(groups)):
        groups[i] = list(map(int, groups[i].split(',')))
    # print(groups)
    groups.sort(key = len)
    # print(groups)
    
    answer = []
    for group in groups:
        for num in group:
            if num not in answer:
                answer.append(num)
                
    return answer

'''
- s[2:-2] -> 가장 바깥의 {{, }} 없애기
- .split("},{") -> 문자열 분해해서 list로 만들기
- list(map(int, ...)) -> 문자열 숫자를 정수 리스트로 만들기
- groups.sort(key=len) -> 각 원소의 len() 값을 기준으로 정렬
'''