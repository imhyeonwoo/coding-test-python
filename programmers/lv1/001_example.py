def solution(numbers):
    return [number * 2 for number in numbers]


if __name__ == "__main__":
    assert solution([1, 2, 3, 4]) == [2, 4, 6, 8]
    assert solution([]) == []
    assert solution([-1, 0, 5]) == [-2, 0, 10]
    print("모든 테스트 통과")
