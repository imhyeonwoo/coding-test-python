# Python 코딩테스트 초반 필수 자료형 메서드 정리

코딩테스트를 처음 준비할 때 자주 헷갈리는 **자료형별 추가·삭제·조회 메서드**를 정리한 문서입니다.

---

# 1. 리스트 `list`

```python
arr = [1, 2, 3]
```

## 값 하나 추가

```python
arr.append(4)
```

결과:

```python
[1, 2, 3, 4]
```

## 여러 값 추가

```python
arr.extend([4, 5])
```

결과:

```python
[1, 2, 3, 4, 5]
```

주의:

```python
arr.append([4, 5])
```

위 코드는 리스트 `[4, 5]` 자체를 하나의 원소로 추가합니다.

```python
[1, 2, 3, [4, 5]]
```

## 원하는 위치에 추가

```python
arr.insert(1, 10)
```

결과:

```python
[1, 10, 2, 3]
```

## 값을 찾아 삭제

```python
arr.remove(2)
```

첫 번째 `2` 하나만 삭제합니다.

값이 없으면 다음 오류가 발생합니다.

```text
ValueError
```

## 인덱스로 삭제하면서 값 받기

```python
x = arr.pop()
```

마지막 원소를 삭제하고 반환합니다.

```python
x = arr.pop(1)
```

1번 인덱스의 원소를 삭제하고 반환합니다.

## 전부 삭제

```python
arr.clear()
```

## 개수 세기

```python
arr.count(2)
```

## 위치 찾기

```python
arr.index(2)
```

처음 등장한 `2`의 인덱스를 반환합니다.

값이 없으면 오류가 발생합니다.

## 정렬

```python
arr.sort()
```

원본 리스트를 직접 오름차순으로 정렬합니다.

```python
arr.sort(reverse=True)
```

원본 리스트를 내림차순으로 정렬합니다.

```python
new_arr = sorted(arr)
```

원본은 그대로 두고 정렬된 새 리스트를 반환합니다.

---

# 2. 집합 `set`

```python
s = {1, 2, 3}
```

## 값 하나 추가

```python
s.add(4)
```

집합은 `append()`가 아니라 `add()`를 사용합니다.

## 여러 값 추가

```python
s.update([4, 5, 6])
```

```python
s.update({4, 5, 6})
```

둘 다 가능합니다.

## 값 삭제

```python
s.remove(2)
```

값이 없으면 오류가 발생합니다.

```python
s.discard(2)
```

값이 없어도 오류가 발생하지 않습니다.

정리:

```python
remove()   # 값이 없으면 오류
discard()  # 값이 없어도 오류 없음
```

## 임의의 원소 삭제

```python
x = s.pop()
```

집합은 순서를 보장하지 않으므로 어떤 값이 삭제될지 기대하면 안 됩니다.

## 전부 삭제

```python
s.clear()
```

## 중복 제거

```python
arr = [1, 1, 2, 2, 3]
s = set(arr)
```

결과:

```python
{1, 2, 3}
```

단, 기존 순서를 유지해야 한다면 `set()`만 사용하면 안 됩니다.

## 집합 연산

```python
a = {1, 2, 3}
b = {2, 3, 4}
```

합집합:

```python
a | b
a.union(b)
```

결과:

```python
{1, 2, 3, 4}
```

교집합:

```python
a & b
a.intersection(b)
```

결과:

```python
{2, 3}
```

차집합:

```python
a - b
a.difference(b)
```

결과:

```python
{1}
```

대칭 차집합:

```python
a ^ b
```

결과:

```python
{1, 4}
```

---

# 3. 딕셔너리 `dict`

```python
d = {}
```

딕셔너리는 `append()`나 `add()`가 아니라 키를 이용해 값을 저장합니다.

## 값 추가 또는 수정

```python
d["apple"] = 3
```

```python
d["apple"] = 5
```

같은 키가 이미 있으면 값이 수정됩니다.

## 값 조회

```python
d["apple"]
```

키가 없으면 다음 오류가 발생합니다.

```text
KeyError
```

안전하게 조회하려면 `get()`을 사용합니다.

```python
d.get("apple")
```

키가 없으면 `None`을 반환합니다.

기본값을 지정할 수도 있습니다.

```python
d.get("apple", 0)
```

이 코드는 다음 뜻입니다.

> 딕셔너리 `d`에서 `"apple"` 키의 값을 가져오고, 키가 없으면 `0`을 반환한다.

예시:

```python
d = {"apple": 3, "banana": 5}

print(d.get("apple", 0))   # 3
print(d.get("orange", 0))  # 0
```

## 빈도 세기

```python
count = {}

for ch in "banana":
    count[ch] = count.get(ch, 0) + 1
```

결과:

```python
{'b': 1, 'a': 3, 'n': 2}
```

코딩테스트에서 매우 자주 사용하는 패턴입니다.

## 키 삭제

```python
del d["apple"]
```

키가 없으면 오류가 발생합니다.

```python
value = d.pop("apple")
```

키를 삭제하면서 값을 반환합니다.

안전하게 사용하려면:

```python
value = d.pop("apple", 0)
```

키가 없으면 `0`을 반환합니다.

## 키, 값, 쌍 순회

키 순회:

```python
for key in d:
    print(key)
```

```python
for key in d.keys():
    print(key)
```

값 순회:

```python
for value in d.values():
    print(value)
```

키와 값을 함께 순회:

```python
for key, value in d.items():
    print(key, value)
```

---

# 4. 문자열 `str`

```python
text = "hello"
```

문자열은 내용을 직접 수정할 수 없는 불변 자료형입니다.

```python
text[0] = "H"
```

위 코드는 오류가 발생합니다.

문자열을 변경하려면 새 문자열을 만들어 다시 저장해야 합니다.

## 문자열 교체

```python
text = text.replace("h", "H")
```

`replace()`는 원본 문자열을 직접 변경하지 않습니다.

```python
text.replace("h", "H")
```

이렇게 반환값을 저장하지 않으면 변경 결과가 사라집니다.

## 문자열 나누기

```python
"a,b,c".split(",")
```

결과:

```python
["a", "b", "c"]
```

공백 기준:

```python
"a b c".split()
```

결과:

```python
["a", "b", "c"]
```

## 문자열 합치기

```python
"".join(["a", "b", "c"])
```

결과:

```python
"abc"
```

```python
"-".join(["a", "b", "c"])
```

결과:

```python
"a-b-c"
```

## 앞뒤 공백 제거

```python
text.strip()
```

왼쪽 공백만 제거:

```python
text.lstrip()
```

오른쪽 공백만 제거:

```python
text.rstrip()
```

## 대소문자 변환

```python
text.upper()
text.lower()
```

## 문자 종류 확인

```python
ch.isdigit()   # 숫자 문자인가
ch.isalpha()   # 알파벳 문자인가
ch.isalnum()   # 알파벳 또는 숫자인가
ch.isspace()   # 공백 문자인가
ch.islower()   # 소문자인가
ch.isupper()   # 대문자인가
```

예시:

```python
"3".isdigit()  # True
"a".isalpha()  # True
```

## 시작과 끝 확인

```python
text.startswith("he")
text.endswith("lo")
```

## 문자열 찾기

```python
text.find("l")
```

찾지 못하면 `-1`을 반환합니다.

```python
text.index("l")
```

찾지 못하면 오류가 발생합니다.

---

# 5. 튜플 `tuple`

```python
t = (1, 2, 3)
```

튜플은 값을 변경할 수 없습니다.

```python
t.append(4)
t.add(4)
t[0] = 10
```

위 코드는 모두 사용할 수 없습니다.

튜플은 함수에서 여러 값을 반환할 때 자주 사용합니다.

```python
def calc(a, b):
    return a + b, a - b
```

```python
x, y = calc(5, 3)
```

---

# 6. 자료형별 값 추가 방법

값 하나를 추가할 때:

```python
list.append(x)
set.add(x)
dict[key] = value
```

여러 값을 추가할 때:

```python
list.extend(iterable)
set.update(iterable)
dict.update(other_dict)
```

예시:

```python
arr.extend([3, 4])
s.update([3, 4])
d.update({"a": 1, "b": 2})
```

---

# 7. 삭제 메서드 비교

## 리스트

```python
arr.remove(value)  # 값을 찾아 첫 번째 값 삭제
arr.pop(index)     # 인덱스로 삭제하고 값 반환
del arr[index]     # 인덱스로 삭제
```

## 집합

```python
s.remove(value)   # 값이 없으면 오류
s.discard(value)  # 값이 없어도 오류 없음
s.pop()           # 임의의 원소 삭제
```

## 딕셔너리

```python
d.pop(key)  # 키를 삭제하고 값 반환
del d[key]  # 키 삭제
```

---

# 8. `in`의 의미

`in`은 자료형에 따라 검사 대상이 조금 다릅니다.

## 리스트

```python
3 in [1, 2, 3]
```

값이 있는지 검사합니다.

## 집합

```python
3 in {1, 2, 3}
```

값이 있는지 검사합니다.

일반적으로 리스트보다 집합에서의 검색이 빠릅니다.

## 문자열

```python
"a" in "banana"
```

문자나 부분 문자열이 있는지 검사합니다.

## 딕셔너리

```python
"a" in {"a": 10, "b": 20}
```

딕셔너리에서는 **키가 있는지** 검사합니다.

값을 검사하려면:

```python
10 in d.values()
```

---

# 9. 빈 자료형 만들 때 주의

빈 리스트:

```python
arr = []
arr = list()
```

빈 딕셔너리:

```python
d = {}
d = dict()
```

빈 집합:

```python
s = set()
```

주의:

```python
s = {}
```

위 코드는 빈 집합이 아니라 빈 딕셔너리입니다.

---

# 10. 코딩테스트에서 자주 사용하는 조합

## 중복 제거하면서 기존 순서 유지

```python
seen = set()
answer = []

for x in arr:
    if x not in seen:
        seen.add(x)
        answer.append(x)
```

`set`은 이미 나온 값인지 확인하고, `list`는 기존 순서를 저장합니다.

## 등장 횟수 세기

```python
count = {}

for x in arr:
    count[x] = count.get(x, 0) + 1
```

## 조건에 맞는 값만 리스트로 만들기

```python
answer = [x for x in arr if x % 2 == 0]
```

## 문자열에서 특정 문자 제외

```python
answer = "".join(ch for ch in text if ch not in "aeiou")
```

## 인덱스와 값을 함께 사용

```python
for i, value in enumerate(arr):
    print(i, value)
```

## 두 리스트를 함께 순회

```python
for a, b in zip(arr1, arr2):
    print(a, b)
```

---

# 11. 우선 익혀둘 핵심 메서드

```text
리스트
- append
- extend
- insert
- remove
- pop
- sort

집합
- add
- update
- remove
- discard

딕셔너리
- get
- items
- values
- keys
- pop

문자열
- split
- join
- replace
- strip
- find
- startswith
- endswith

기타
- sorted
- in
- not in
- enumerate
- zip
```

---

# 핵심 암기

```python
리스트에 하나 추가   → append()
집합에 하나 추가     → add()
딕셔너리에 값 저장   → dict[key] = value
```

```python
리스트에 여러 개 추가 → extend()
집합에 여러 개 추가   → update()
딕셔너리 여러 개 추가 → update()
```
