import heapq as hq

def solution(n, k, enemy):
    heap = []

    cnt = 0

    for i in range(len(enemy)):
        n -= enemy[i]
        hq.heappush(heap, -enemy[i])

        if n >= 0:
            cnt += 1
        else:
            if heap and k > 0:
                n += (-hq.heappop(heap))
                k -= 1
                cnt += 1

                if n < 0:
                    break

    return cnt