# Python 코딩테스트 문자열 메서드 정리

코딩테스트에서 자주 사용하는 문자열 메서드인  
`split()`, `join()`, `startswith()`, `endswith()`, `replace()`, `strip()`을 정리한다.

---

## 1. `split()`

문자열을 특정 기준으로 나누고, 그 결과를 **리스트**로 반환한다.

### 기본 사용법

```python
s = "i love python"

result = s.split()

print(result)
# ['i', 'love', 'python']
```

`split()`에 아무것도 넣지 않으면 공백을 기준으로 나눈다.

연속된 공백은 하나의 구분자로 처리하며, 문자열 앞뒤의 공백도 자동으로 무시한다.

```python
s = "   i    love   python   "

print(s.split())
# ['i', 'love', 'python']
```

### 특정 문자를 기준으로 나누기

```python
s = "apple,banana,orange"

print(s.split(","))
# ['apple', 'banana', 'orange']
```

### 주의점

`split()`과 `split(" ")`은 동작이 다르다.

```python
s = "a   b"

print(s.split())
# ['a', 'b']

print(s.split(" "))
# ['a', '', '', 'b']
```

`split(" ")`은 공백 한 글자마다 정확히 자르므로 빈 문자열이 생길 수 있다.

### 코테 활용

```python
def solution(my_string):
    return my_string.split()
```

---

## 2. `join()`

문자열 여러 개를 하나의 문자열로 이어 붙인다.

### 기본 사용법

```python
words = ["i", "love", "python"]

result = " ".join(words)

print(result)
# i love python
```

구조는 다음과 같다.

```python
"연결할 문자열".join(문자열 리스트)
```

### 구분자 없이 연결하기

```python
arr = ["a", "b", "c"]

print("".join(arr))
# abc
```

### 다른 구분자로 연결하기

```python
arr = ["2026", "07", "10"]

print("-".join(arr))
# 2026-07-10
```

### 주의점

`join()`은 문자열만 연결할 수 있다.

```python
numbers = [1, 2, 3]

# "".join(numbers)  # 오류 발생
```

정수를 문자열로 변환해야 한다.

```python
numbers = [1, 2, 3]

print("".join(map(str, numbers)))
# 123
```

### 코테 활용

```python
def solution(arr):
    return "".join(arr)
```

---

## 3. `startswith()`

문자열이 특정 문자열로 **시작하는지** 확인한다.

결과는 `True` 또는 `False`이다.

```python
s = "programmers"

print(s.startswith("pro"))
# True

print(s.startswith("gram"))
# False
```

### 코테 활용

```python
def solution(my_string, prefix):
    return int(my_string.startswith(prefix))
```

`True`는 `1`, `False`는 `0`으로 변환할 수 있다.

```python
int(True)   # 1
int(False)  # 0
```

### 슬라이싱으로 표현하면

```python
my_string[:len(prefix)] == prefix
```

하지만 `startswith()`가 의미를 더 명확하게 보여 준다.

---

## 4. `endswith()`

문자열이 특정 문자열로 **끝나는지** 확인한다.

결과는 `True` 또는 `False`이다.

```python
s = "banana"

print(s.endswith("ana"))
# True

print(s.endswith("nan"))
# False
```

### 코테 활용

```python
def solution(my_string, suffix):
    return int(my_string.endswith(suffix))
```

### 슬라이싱으로 표현하면

```python
my_string[-len(suffix):] == suffix
```

예시:

```python
s = "banana"

print(s[-3:])
# ana
```

`endswith()`가 접미사 검사라는 의도를 더 직접적으로 표현한다.

---

## 5. `replace()`

문자열 안의 특정 부분을 다른 문자열로 바꾼다.

### 기본 사용법

```python
s = "hello world"

result = s.replace("world", "python")

print(result)
# hello python
```

### 특정 문자 제거하기

빈 문자열 `""`로 바꾸면 제거할 수 있다.

```python
s = "banana"

print(s.replace("a", ""))
# bnn
```

### 모든 일치 항목이 변경됨

```python
s = "aaa"

print(s.replace("a", "b"))
# bbb
```

### 변경 횟수 제한

세 번째 인자로 바꿀 횟수를 지정할 수 있다.

```python
s = "aaa"

print(s.replace("a", "b", 1))
# baa
```

### 주의점

문자열은 원본이 직접 변경되지 않는다.

```python
s = "hello"

s.replace("h", "H")

print(s)
# hello
```

변경 결과를 변수에 다시 저장해야 한다.

```python
s = s.replace("h", "H")

print(s)
# Hello
```

### 코테 활용

```python
def solution(my_string, letter):
    return my_string.replace(letter, "")
```

---

## 6. `strip()`

문자열의 **앞뒤**에 있는 공백이나 특정 문자를 제거한다.

### 앞뒤 공백 제거

```python
s = "   hello   "

print(s.strip())
# hello
```

문자열 중간의 공백은 제거하지 않는다.

```python
s = "   hello world   "

print(s.strip())
# hello world
```

### 왼쪽만 제거: `lstrip()`

```python
s = "   hello   "

print(s.lstrip())
# hello   
```

### 오른쪽만 제거: `rstrip()`

```python
s = "   hello   "

print(s.rstrip())
#    hello
```

### 특정 문자 제거

```python
s = "###hello###"

print(s.strip("#"))
# hello
```

### 주의점

`strip("abc")`는 `"abc"`라는 문자열 덩어리를 제거하는 것이 아니다.

앞뒤에서 `a`, `b`, `c` 중 하나에 해당하는 문자를 계속 제거한다.

```python
s = "abcbananaacb"

print(s.strip("abc"))
# nan
```

문자열 중간에 있는 문자는 제거되지 않는다.

---

# 한눈에 보기

| 메서드 | 기능 | 반환 자료형 |
|---|---|---|
| `split()` | 문자열을 나누기 | `list` |
| `join()` | 문자열들을 연결하기 | `str` |
| `startswith()` | 특정 문자열로 시작하는지 확인 | `bool` |
| `endswith()` | 특정 문자열로 끝나는지 확인 | `bool` |
| `replace()` | 특정 문자열 바꾸기 | `str` |
| `strip()` | 문자열 앞뒤 공백 또는 문자 제거 | `str` |

---

# 자주 쓰는 형태

```python
# 공백 기준으로 문자열 나누기
words = s.split()

# 문자열 리스트 이어 붙이기
result = "".join(words)

# 접두사 확인
s.startswith(prefix)

# 접미사 확인
s.endswith(suffix)

# 특정 문자 제거
s.replace(target, "")

# 앞뒤 공백 제거
s.strip()
```

---

# 코딩테스트 핵심 정리

단순 반복문으로도 풀 수 있지만, 문자열 메서드를 사용하면 코드가 짧아지고 의미가 명확해진다.

```python
# 접미사 판별
return int(my_string.endswith(is_suffix))
```

```python
# 특정 문자열이 포함된 원소 제거
return [word for word in strArr if "ad" not in word]
```

```python
# 여러 공백을 기준으로 단어 나누기
return my_string.split()
```

처음에는 반복문으로 동작 원리를 이해하고, 익숙해진 뒤 문자열 메서드와 리스트 컴프리헨션을 사용하는 것이 좋다.
