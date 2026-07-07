def operator(a, b):
    add_val = a + b
    sub_val = a - b
    mul_val = a * b
    div_val = a / b
    
    return add_val, sub_val, mul_val, div_val

a, b, c, d = operator(7, 3)
print(f"add = {a}, sub = {b}, mul = {c}, div = {d}")