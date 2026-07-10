'''
알파벳 대소문자로만 이루어진 문자열 my_string이 주어질 때, 
my_string에서 'A'의 개수, my_string에서 'B'의 개수,..., my_string에서 'Z'의 개수, 
my_string에서 'a'의 개수, my_string에서 'b'의 개수,..., my_string에서 'z'의 개수를 
순서대로 담은 길이 52의 정수 배열을 return 하는 solution 함수를 작성해 주세요.
'''

# C와 달리 정수와 문자 자료형 바로 연산 안됨

'''
ord() 함수
: 문자 하나를 유니코드 정수값으로 변환
- 문자 하나만 넣을 수 있음 : ord("AB") 같은거 안됨
ord('A')  # 65
ord('B')  # 66
ord('a')  # 97
ord('0')  # 48

- 문자를 인덱스로 바꿀 때 자주 사용
'''

'''
chr() 함수
: ord() 함수와 반대
  정수 유니코드 값을 문자로 변환
chr(65)  # 'A'
chr(66)  # 'B'
chr(97)  # 'a'
chr(48)  # '0'
'''

'''
ord(문자)   # 문자 → 정수
chr(정수)   # 정수 → 문자
'''
# 이를 응용한 나의 풀이 : 좀 비효율적
def solution(my_string):
    answer = [0] * 52
    # print(ord("A"), ord("Z"), ord("a"), ord("z"))   # 65 90 97 122
    for ch in my_string:
        for i in range(65, 123):
            if ord(ch) == i:
                if 65 <= ord(ch) <= 90:
                    answer[i-65] += 1
                elif 97 <= ord(ch) <= 122:
                    answer[i-65-6] += 1
    return answer

# 개선 : 안쪽 for i in range(65, 123)가 필요 없
def solution(my_string):
    answer = [0] * 52

    for ch in my_string:
        if 'A' <= ch <= 'Z':
            answer[ord(ch) - ord('A')] += 1
        else:
            answer[26 + ord(ch) - ord('a')] += 1

    return answer