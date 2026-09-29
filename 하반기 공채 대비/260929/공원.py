def solution(mats, park):
    mats.sort(reverse = True)
    
    rows = len(park)
    cols = len(park[0])
    
    def can(sr, sc, mat):
        if sr + mat > rows or sc + mat > cols:
            return False
        
        for i in range(sr, sr+mat):
            for j in range(sc, sc+mat):
                if park[i][j] != "-1":
                    return False
        
        return True
    
    possibles = []
    
    for i in range(rows):
        for j in range(cols):
            if park[i][j] == "-1":
                for mat in mats:
                    if can(i, j, mat):
                        if mat == max(mats):
                            return mat
                        possibles.append(mat)
    
    if possibles:
        return max(possibles)
    
    return -1