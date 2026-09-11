#include <stdio.h>
#include <stdbool.h>
#include <stdlib.h>

// 파라미터로 주어지는 문자열은 const로 주어집니다. 변경하려면 문자열을 복사해서 사용하세요.
int solution(int n, const char* control) {
    for (int i = 0; i < strlen(control); i++) {
        char current = control[i];
        
        if (current == 'w')
            n++;
        else if (current == 's')
            n--;
        else if (current == 'd')
            n += 10;
        else if (current == 'a')
            n -= 10;
    }
    
    return n;
}

/*   'a' = 문자 하나, "a" = 문자열
- Python과 달리 ""랑 ''랑 다름!!
*/