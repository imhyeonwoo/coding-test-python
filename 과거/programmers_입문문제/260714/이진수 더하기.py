'''
이진수를 의미하는 두 개의 문자열 bin1과 bin2가 매개변수로 주어질 때, 
두 이진수의 합을 return하도록 solution 함수를 완성해주세요.
https://school.programmers.co.kr/learn/courses/30/lessons/120885
'''
# 간단 풀이 : int("문자열", 진법), bin(정수)
def solution(bin1, bin2):
    bin1 = int(bin1, 2)
    bin2 = int(bin2, 2)

    return bin(bin1 + bin2)[2:]

# carry 사용 풀이
def solution(bin1, bin2):
    i = len(bin1) - 1
    j = len(bin2) - 1

    carry = 0
    answer = []

    while i >= 0 or j >= 0 or carry:
        total = carry

        if i >= 0:
            total += int(bin1[i])
            i -= 1

        if j >= 0:
            total += int(bin2[j])
            j -= 1

        answer.append(str(total % 2))
        carry = total // 2

    return ''.join(answer[::-1])