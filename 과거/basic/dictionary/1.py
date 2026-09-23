data = dict()

data["사과"] = "Apple"
data["바나나"] = "Banana"
data["코코넛"] = "Coconut"

print(data)

# key_list = data.keys()
# value_list = data.values()
key_list = list(data.keys())
value_list = list(data.values())

print(key_list)
print(value_list)

for key in data:
    print(key)

for key, value in data.items():
    print(key, value)

d = {
    'Alex' : 97,
    'Kyle' : 96
}
for key in d:
    print(key)
for key in d.keys():
    print(key)
for value in d.values():
    print(value)
for key, value in d.items():
    print(key, value)
for key, value in d.items():
    # print({key} + " " + {value})
    print(f"{key} {value}")