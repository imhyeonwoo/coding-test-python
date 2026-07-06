# Programmers Coding Test Practice

프로그래머스 코딩테스트를 Python 3.9로 연습하기 위한 저장소입니다.

이 저장소의 목적은 파이썬 문법을 깊게 공부하는 것이 아니라, 제한 시간 안에 `solution()` 함수를 직접 구현하는 감각을 기르는 것입니다.  
모든 문제는 프로그래머스 방식에 맞춰 `solution()` 함수 형태로 풀이하며, 외부 라이브러리나 별도 테스트 프레임워크 없이 Python 표준 라이브러리와 `assert`만 사용합니다.

---

## 목표

- 프로그래머스 코딩테스트 환경에 익숙해지기
- `solution()` 함수 기반 문제 풀이 연습
- Python 기본 문법과 표준 라이브러리 손에 익히기
- AI 자동완성이나 과한 IDE 편의기능 없이 직접 구현하는 훈련
- Lv.1을 빠르게 통과하고 Lv.2 문제를 안정적으로 풀 수 있는 상태 만들기

---

## 폴더 구조

```text
coding-test-python/
├─ programmers/
│  ├─ lv1/       # Lv.1 문제 풀이
│  ├─ lv2/       # Lv.2 문제 풀이
│  └─ retry/     # 다시 풀 문제 모음
├─ templates/    # 새 문제용 기본 템플릿
├─ notes/        # 패턴 치트시트와 오답 기록
└─ README.md
```

---

## 프로그래머스 풀이 방식

프로그래머스는 터미널에서 직접 입력을 받는 방식이 아닙니다.  
사이트가 자동으로 `solution()` 함수를 호출하고, 인자를 넣어줍니다.

예를 들어 문제에서 다음과 같은 함수가 주어지면:

```python
def solution(participant, completion):
    ...
```

프로그래머스 채점기는 내부적으로 다음처럼 호출한다고 생각하면 됩니다.

```python
solution(["leo", "kiki", "eden"], ["eden", "kiki"])
```

따라서 이 저장소에서는 `input()`을 사용하지 않고, 문제에서 주어진 함수 인자만 사용해 풀이합니다.

---

## 로컬 테스트 방식

VSCode에서는 프로그래머스처럼 `solution()`을 자동 호출해주지 않기 때문에, 아래처럼 `assert`를 사용해 직접 테스트합니다.

```python
def solution(numbers):
    answer = []

    for x in numbers:
        answer.append(x * 2)

    return answer


if __name__ == "__main__":
    assert solution([1, 2, 3]) == [2, 4, 6]
    assert solution([4, 5]) == [8, 10]
    print("모든 테스트 통과")
```

`assert`는 결과가 맞으면 아무 에러 없이 넘어가고, 틀리면 에러를 발생시킵니다.  
`모든 테스트 통과`가 출력되면 예제 테스트를 통과한 것입니다.

---

## 실행 방법

터미널에서 문제 파일을 직접 실행합니다.

```powershell
python .\programmers\lv1\001_example.py
```

예시:

```powershell
python .\programmers\lv1\002_완주하지_못한_선수.py
python .\programmers\lv2\001_기능개발.py
```

`python` 명령어가 동작하지 않으면 다음 명령어를 사용합니다.

```powershell
py .\programmers\lv1\001_example.py
```

---

## 새 문제 풀이 방법

1. `templates/programmers_template.py`를 복사합니다.
2. 난이도에 맞는 폴더에 붙여넣습니다.
3. 파일명을 순번과 문제 이름으로 바꿉니다.

예시:

```text
programmers/lv1/002_완주하지_못한_선수.py
programmers/lv2/001_기능개발.py
```

4. 문제에서 주어진 함수 형태에 맞게 `solution()`의 매개변수를 수정합니다.
5. `solution()` 내부에 풀이를 작성합니다.
6. 문제의 입출력 예시를 `assert`로 작성합니다.
7. 터미널에서 파일을 실행합니다.
8. 통과하면 프로그래머스 에디터에 직접 다시 작성해서 제출합니다.

---

## 기본 템플릿

```python
# 자주 쓰는 표준 라이브러리
# 필요한 것만 주석 해제해서 사용한다.
# from collections import Counter, defaultdict, deque
# from itertools import combinations, permutations
# from bisect import bisect_left, bisect_right
# import heapq
# import math


def solution(data):
    # TODO: 풀이 작성
    return data


if __name__ == "__main__":
    # 문제의 입출력 예시로 교체
    assert solution([1, 2, 3]) == [1, 2, 3]
    print("모든 테스트 통과")
```

---

## 연습 루틴

문제를 풀 때는 아래 순서를 지킵니다.

1. 문제 설명과 제한사항을 정확히 읽습니다.
2. 바로 코딩하지 않고 공책에 풀이를 3~5분 정리합니다.
3. 시간복잡도를 먼저 예상합니다.
4. VSCode에서 자동완성에 의존하지 않고 직접 구현합니다.
5. 문제의 입출력 예시를 `assert`로 작성해 실행합니다.
6. 직접 만든 예외 케이스도 1~2개 추가합니다.
7. 로컬 테스트가 통과하면 프로그래머스 에디터에 직접 다시 작성합니다.
8. 틀린 문제는 `programmers/retry/`에 모으고 `notes/mistake_log.md`에 기록합니다.

---

## 문제 풀 때 체크할 것

- 입력 크기가 최대 몇 개인가?
- O(N), O(N log N), O(N²) 중 어디까지 가능한가?
- 동명이인, 중복값, 빈 리스트, 길이 1 같은 예외가 있는가?
- 정렬이 필요한가?
- 해시가 필요한가?
- 큐, 스택, 힙이 필요한가?
- 완전탐색으로 가능한 크기인가?
- 반환값의 자료형이 정확한가?

---

## 자주 쓰는 표준 라이브러리

```python
from collections import Counter, defaultdict, deque
from itertools import combinations, permutations
from bisect import bisect_left, bisect_right
import heapq
import math
```

외부 라이브러리는 사용하지 않습니다.  
`numpy`, `pandas`, `pytest` 등은 코딩테스트 환경에서 사용할 수 없다고 생각하고 연습합니다.

---

## 오답 관리

틀린 문제는 그냥 넘어가지 않고 반드시 기록합니다.

기록 위치:

```text
notes/mistake_log.md
```

기록할 내용:

```text
날짜:
문제명:
난이도:
틀린 이유:
놓친 예외:
다시 풀 날짜:
한 줄 교훈:
```

다시 풀 문제는 아래 폴더에 모읍니다.

```text
programmers/retry/
```
