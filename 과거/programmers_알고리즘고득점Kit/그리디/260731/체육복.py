'''

'''
# 틀린 나의 풀이
def solution(n, lost, reserve):
    clothes = [1] * n
    for i in range(1, n + 1):
        if i in set(lost):
            clothes[i-1] -= 1 
        if i in set(reserve):
            clothes[i-1] += 1
    
    for i, student in enumerate(clothes):
        # print(clothes)
        if student == 0:
            if i - 1 >= 0 and clothes[i-1] > 1:
                left = clothes[i-1]
            if i + 1 < n and clothes[i+1] > 1:
                right = clothes[i+1]
            if left >= right:
                clothes[i - 1] -= 1
            else:
                clothes[i + 1] -= 1
            clothes[i] += 1
            
    return n - clothes.count(0)

# 수정 풀이
def solution(n, lost, reserve):
    clothes = [1] * n
    for i in range(1, n + 1):
        if i in set(lost):
            clothes[i-1] -= 1 
        if i in set(reserve):
            clothes[i-1] += 1
    
    for i, student in enumerate(clothes):
        # print(clothes)
        if student == 0:
            if i - 1 >= 0 and clothes[i-1] > 1:
                clothes[i-1] -= 1
                clothes[i] += 1     # student += 1 하면 안됨!!
                
            elif i + 1 < n and clothes[i+1] > 1:
                clothes[i+1] -= 1
                clothes[i] += 1
            
    return n - clothes.count(0)