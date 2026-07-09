'''
정수로 이루어진 문자열 n_str이 주어질 때, 
n_str의 가장 왼쪽에 처음으로 등장하는 0들을 뗀 문자열을 return하도록 solution 함수를 완성해주세요.
'''
def solution(n_str):
    for i in range(len(n_str)):
        if n_str[i] != "0":
            return n_str[i:]

'''
n_str[i] != 0: 하면 안됨
- 문자 "0"과 숫자 0을 구분하자
- n_str[i]는 문자열에서 꺼낸 값이라서 자료형이 str
'''

# 더 간단한 풀이
def solution(n_str):
    return n_str.lstrip("0")

''' strip(), lstrip(), rstrip()
- 문자열에서 양끝에 붙어있는 문자들을 제거하는 함수
    - strip() : 양쪽 제거
    - lstrip() : 왼쪽 제거
    - rstrip() : 오른쪽 제거

- 기본 형태
문자열.strip()
문자열.lstrip()
문자열.rstrip()
    - 괄호 안에 아무것도 없으면 공백 제거

- 코딩테스트에서 주로 사용되는거
s = input().strip()
    - input()은 보통 사용자가 입력한 문자열을 가져오는데, 앞뒤 공백이 섞일 수 있거나 문제에서 공백을 제거해야 할 때 strip()을 씀.    
'''