# ========== 조건문 ==========
score = 89
if score >= 90:
    print("A")
elif 80 <= score < 90:
    print("B")
elif 70 <= score < 80:
    pass                # 디버깅용 -> 나중에 소스코드 입력하고 싶지만 에러는 안 뜨게 하고 싶을 때
else:
    print("Fail")

# 조건부 표현식 (Conditional Expression) : if ~ else를 한 줄에 작성
# A if 조건 else B
result = "Pass" if score >= 80 else "Fail"
print(f"result : {result}")

# ========== 반복문 ==========
i = 0
result = 0
while i <= 9:
    if i % 2 == 0:
        result += i
    i += 1
print(result)

j = 0
result = 0
for j in range(10):
    if j % 2 == 0:
        result += j
print(result)

# range(start, end+1, step)
result = 0
for i in range(1, 10, 2):   # C에서 for(i = 1; i < 10; i += 2)랑 동일
    result += i
print(result)

# continue : 반복문에서 남은 코드 실행 건너뛰고 다음 반복 실행
result = 0
for i in range(1, 10):
    if i % 2 == 0:
        continue
    result += i
print(result)

scores = [90, 85, 77, 65, 97]
cheating_students = {2, 4}      # 부정행위 학생 index
for i in range(5):
    if (i + 1) in cheating_students:
        continue
    if scores[i] >= 80:
        print(f"{i + 1}번 학생 : Pass")
    else:
        print(f"{i + 1}번 학생 : Fail")

# break
i = 1
while(True):
    print(i, end = " ")
    if i == 5: break
    i += 1