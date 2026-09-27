# 거듭 수정해서 겨우 푼 풀이 (근데 90점)
def solution(mats, park):
    mats.sort(reverse = True)
    
    rows = len(park)
    cols = len(park[0])
        
    def detect(start_r, start_c, mat):
        # row : start_r ~ start_r + mat -1
        # col : start_c ~ start_c + mat - 1
        if start_r + mat -1 >= rows or start_c + mat - 1 >= cols:
            return False
        
        for row in range(start_r, start_r+mat):
            for col in range(start_c, start_c+mat):
                if park[row][col] != '-1':
                    return False
        
        return True
    
    possibles = []
    
    for i in range(rows):
        for j in range(cols):
            if park[i][j] == '-1':
                # 여기서부터 확장해보기 -> 제일 큰 돗자리부터 깔아보기
                for mat in mats:
                    if detect(i, j, mat):
                        # print(f"시작:{i,j}, 길이:{mat}, {detect(i, j, mat)}")
                        if mat not in possibles:
                            possibles.append(mat)
                            
    return max(possibles)


# possibles가 비어있을 수 있음!!
def solution(mats, park):
    mats.sort(reverse = True)
    
    rows = len(park)
    cols = len(park[0])
        
    def detect(start_r, start_c, mat):
        # row : start_r ~ start_r + mat -1
        # col : start_c ~ start_c + mat - 1
        if start_r + mat -1 >= rows or start_c + mat - 1 >= cols:
            return False
        
        for row in range(start_r, start_r+mat):
            for col in range(start_c, start_c+mat):
                if park[row][col] != '-1':
                    return False
        
        return True
    
    possibles = []
    
    for i in range(rows):
        for j in range(cols):
            if park[i][j] == '-1':
                # 여기서부터 확장해보기 -> 제일 큰 돗자리부터 깔아보기
                for mat in mats:
                    if detect(i, j, mat):
                        # print(f"시작:{i,j}, 길이:{mat}, {detect(i, j, mat)}")
                        if mat not in possibles:
                            possibles.append(mat)
    if possibles:                       
        return max(possibles)
    
    return -1