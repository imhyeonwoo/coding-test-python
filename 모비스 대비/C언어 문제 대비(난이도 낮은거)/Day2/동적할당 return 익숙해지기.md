## 배열 관련 C 문제에서 동적 할당 나올 때
```c
#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

// numbers_len은 배열 numbers의 길이입니다.
int* solution(int numbers[], size_t numbers_len, int num1, int num2) {
    // return 값은 malloc 등 동적 할당을 사용해주세요. 할당 길이는 상황에 맞게 변경해주세요.
    int* answer = (int*)malloc(1);
    return answer;
}
```

### return 값은 malloc 등 동적 할당을 사용해주세요
- solution() 안에서 만든 배열을 반환할 거면, 함수가 끝난 뒤에도 살아 있는 메모리여야 하니 malloc 같은 동적 할당을 써라.

**잘못된 방식**
```c
int* solution(...) {
    int answer[10];

    return answer;   // 잘못된 방식
}
```
- answer는 함수 내부의 지역 배열이라서 solution()이 끝나면 유효하지 않음

**올바른 방식**
- malloc으로 만든 메모리는 함수가 끝나도 유지되기 때문에 포인터를 반환할 수 있음
```c
int* solution(...) {
    int* answer = (int*)malloc(10 * sizeof(int));

    return answer;   // 가능
}
```

---

### 할당 길이는 상황에 맞게 변경해주세요
```c
int* answer = (int*)malloc(1);
```
를 그대로 사용하지 말라는 뜻
- `(int*)malloc(1)` : 1 byte만 할당!

- 문제에서 `len`만큼의 `int`를 저장해야하면
```c
int* answer = (int*)malloc(len * sizeof(int));
```