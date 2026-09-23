a = [1,2,3,4,5,6,7,8,9]
print(a)
print(a[-2])

print(a[1:4])

print("\nList Comprehension")
b = [i for i in range(10)]
print(b)

c = [i * i for i in range(10)]
print(c)

d = [i**2 for i in range(10)]
print(d)

e = [i for i in range(20) if i % 2 == 1]
print(e)

n = 4 
m = 3
f = [[0] * m for _ in range(n)]
print(f)

g = [1,3,2,5,2,6]
# g.remove(2)
g = [x for x in g if x != 2]
print(g)
g = [x for x in g if x != 2 and x != 5]
print(g)