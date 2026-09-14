number = "3 17 1 39 8 41 2 32 99 2 22 8 5 123 7 2 63 7 3 46 6 63 2 3 58 76 21 33 8 1"

# temp = number.split()
temp = list(map(int, number.split()))
temp.sort()

print(temp)
print(sum(temp[1:-1]) // len(temp) - 2)