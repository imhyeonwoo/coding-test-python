# stack : LIFO(Last In, First Out)
'''
- 주로 리스트 사용
- .append() : 맨 뒤에 넣기
- .pop() : 맨 뒤에서 꺼내고 그 원소 삭제까지
    - 리스트의 뒤쪽을 스택의 입구라고 생각하기
'''
stack = []
# 데이터 삽입
stack.append("A")
stack.append("B")
stack.append("C")
print(stack)
# 데이터 꺼내기
value = stack.pop()     # 빈 스택에 pop()하면 Error
print(value)
print(stack)

# 가장 위의 값 확인 : -1 인덱스 사용
print(stack[-1])

# 비어있는지 확인
if stack:
    print("stack not empty")

if stack:
    value = stack.pop()
print(value)