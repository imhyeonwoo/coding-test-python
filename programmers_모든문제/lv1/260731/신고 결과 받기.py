'''
https://school.programmers.co.kr/learn/courses/30/lessons/92334
맞췄지만 좀 비효율적인 풀이를 했음 (변수명도...)
'''
# 나의 풀이
def solution(id_list, report, k):
    n = len(id_list)
    report_matrix = [[0] * n for _ in range(n)]
    
    for r in report:
        player, victim = r.split()
        p, v = id_list.index(player), id_list.index(victim)
        report_matrix[p][v] = 1
    # print(report_matrix)
    
    report_count = [0] * n
    for i in range(n):
        for j in range(n):
            if report_matrix[j][i] == 1:
                report_count[i] += 1
    
    # print(report_count)
    
    answer = [0] * n
    for i in range(n):
        for j, bitch in enumerate(report_count):
            if bitch >= k and report_matrix[i][j] == 1:
                answer[i] += 1
    
    return answer
# 풀이 시간 21:30



# 개선 풀이
def solution(id_list, report, k):
    n = len(id_list)

    id_to_index = {     # 사용자 인덱스 딕셔너리 추가 : 사용자의 ID를 인덱스로 빠르게 변환 (성능 향상)
        user_id: index
        for index, user_id in enumerate(id_list)
    }

    report_matrix = [[0] * n for _ in range(n)]

    for record in report:
        reporter, reported = record.split()

        # 같은 사용자를 반복해서 선형 검색하지 않게
        reporter_index = id_to_index[reporter]
        reported_index = id_to_index[reported]

        report_matrix[reporter_index][reported_index] = 1

    report_count = [0] * n

    for reported_index in range(n):
        for reporter_index in range(n):
            if report_matrix[reporter_index][reported_index] == 1:
                report_count[reported_index] += 1

    answer = [0] * n

    for reporter_index in range(n):
        for reported_index, count in enumerate(report_count):
            if (
                count >= k
                and report_matrix[reporter_index][reported_index] == 1
            ):
                answer[reporter_index] += 1

    return answer