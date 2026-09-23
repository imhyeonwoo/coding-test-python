'''
0 이상의 두 정수가 문자열 a, b로 주어질 때, a + b의 값을 문자열로 return 하는 solution 함수를 작성해 주세요.

제한사항
1 ≤ a의 길이 ≤ 100,000
1 ≤ b의 길이 ≤ 100,000
a와 b는 숫자로만 이루어져 있습니다.
a와 b는 정수 0이 아니라면 0으로 시작하지 않습니다.

입출력 예
  a	                              b	                      result
"582"	                        "734"	                  "1316"
"18446744073709551615"	"287346502836570928366" 	"305793246910280479981"
"0"	                             "0"	                    "0"
'''

# 파이썬 정수는 크기 자체는 거의 제한이 없지만, 너무 긴 10진수 문자열을 int()로 바꾸는 데는 보안상 자릿수 제한이 있음
# 문자열 상태에서 직접 덧셈해야함!!!!
# 나의 기존 풀이
def solution(a, b):
    # return str(eval(a + "+" + b))
    return str(int(a) + int(b))

# 수정된 풀이
def solution(a, b):
    i = len(a) - 1
    j = len(b) - 1
    carry = 0
    answer = []

    while i >= 0 or j >= 0:
        x = int(a[i]) if i >= 0 else 0
        y = int(b[j]) if j >= 0 else 0

        total = x + y + carry
        answer.append(str(total % 10))
        carry = total // 10

        i -= 1
        j -= 1

    if carry:
        answer.append(str(carry))

    return ''.join(answer[::-1])