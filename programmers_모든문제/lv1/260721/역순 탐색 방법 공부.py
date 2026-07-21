'''
역순 탐색에는 크게 2가지 방식
1. 슬라이싱 방식
2. range로 인덱스를 역순 순회하는 방식 (추천)

1은 새로운 리스트나 문자열을 생성(즉, 복사)하므로 메모리 좀 더 차지 -> 필요 시에는 사용해야함!
2는 원본 데이터를 그대로 사용
'''
data = ['a', 'b', 'c', 'd', 'e']
i = 4

# 1. 슬라이싱 방식
print("1번 방식")
for index, value in enumerate(data[i - 1::-1]):
    print(index, value)
    # 'd'의 원본 인덱스는 3. 하지만 슬라이싱 결과에서는 인덱스 0


# 2. range() 방식
print("\n2번 방식")
for j in range(i - 1, -1, -1):
    print(j, data[j])