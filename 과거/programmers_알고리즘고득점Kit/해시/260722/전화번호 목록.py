'''
https://school.programmers.co.kr/learn/courses/30/lessons/42577
'''
# 틀린 나의 풀이(점수 : 83.3 / 100.0)
def solution(phone_book):
    phone_book = sorted([str(int(i)) for i in phone_book])      # 문제점 : 앞자리 0인 전화번호의 0이 사라짐
    for i in range(len(phone_book)):
        for j in range(i+1, len(phone_book)):
            if phone_book[i] in phone_book[j]:      # 접두어 부분만 검사해야함
                return False
    return True

# 2트(점수 : 91.7 / 100.0)
def solution(phone_book):
    phone_book = sorted(phone_book)
    for i in range(len(phone_book)):
        for j in range(i+1, len(phone_book)):
            if phone_book[i] in phone_book[j][:len(phone_book[i])]:
                return False
    return True
'''
시간 복잡도 : O(n^2)
'''
# 해시 set을 사용하는 정석 풀이
'''
    긴 전화번호 하나를 보고,
    이 번호가 가질 수 있는 모든 접두어가
    전화번호부에 실제로 존재하는지 확인
'''
def solution(phone_book):
    phone_set = set(phone_book)

    for number in phone_book:
        for i in range(1, len(number)):
            prefix = number[:i]

            if prefix in phone_set:
                return False

    return True

# 정렬을 사용하는 정석 풀이
def solution(phone_book):
    phone_book.sort()   # 문자열을 사전순으로 정렬하면 공통 접두어를 가진 문자열들이 서로 가까이 모인다.

    for i in range(len(phone_book) - 1):
        if phone_book[i + 1].startswith(phone_book[i]):
            return False

    return True

# 해시 딕셔너리를 사용하는 풀이 : set 대신 dict
def solution(phone_book):
    phone_dict = {}

    for number in phone_book:
        phone_dict[number] = True   # 이 문제에서는 value인 True는 실제로 사용하지 않는다.

    for number in phone_book:
        for i in range(1, len(number)):
            if number[:i] in phone_dict:
                return False

    return True
    # 키의 존재 여부만 필요하므로 일반적으로는 dict보다 set이 더 자연스럽긴 함

# 트라이(Trie)를 사용하는 정석 풀이
    # 트라이는 문자열의 접두어를 효율적으로 처리하는 자료구조 (Trie는 접두어 검색을 위해 만들어진 자료구조다)
def solution(phone_book):
    trie = {}

    for number in phone_book:
        node = trie

        for digit in number:
            if "end" in node:
                return False

            if digit not in node:
                node[digit] = {}

            node = node[digit]

        if node:
            return False

        node["end"] = True

    return True