import math

a = 21
b = 14

def lcm(a, b):
    return (a*b) // math.gcd(a, b)

print("최대공약수(GCD) :" , math.gcd(a, b))
print("최소공배수(LCM) :", lcm(a, b))