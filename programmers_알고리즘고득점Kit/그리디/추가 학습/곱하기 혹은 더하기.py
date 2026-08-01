'''
문제 3. 곱하기 혹은 더하기
문제 설명

숫자로만 이루어진 문자열 numbers가 주어집니다.
문자열의 숫자를 왼쪽부터 하나씩 확인하면서, 
현재까지 계산한 결과와 다음 숫자 사이에 다음 연산 중 하나를 넣습니다.

+
*

연산은 일반적인 우선순위를 따르지 않고, 항상 왼쪽에서 오른쪽 순서로 계산합니다.

만들 수 있는 결과 중 가장 큰 값을 반환하도록 solution 함수를 완성하세요.

제한사항
numbers의 길이는 1 이상 20 이하입니다.
numbers는 숫자 0부터 9까지만 포함합니다.
결과는 파이썬 정수 범위 안에 있다고 가정합니다.
숫자의 순서를 변경할 수 없습니다.

입출력 예
numbers	    result
"02984"	    576
"567"	    210
"101"	    2
"123"	    9
'''
numbers = "567"
numbers = [int(n) for n in numbers]
print(numbers)

result = numbers[0]

for i in range(1, len(numbers)):
    num = numbers[i]
    if result + num > result * num:
        result += num
    else:
        result *= num
print(result)