n = 4

def dfs(position, depth=0):
    indent = "  " * depth

    print(f"{indent}dfs({position}) call")

    if position == n:
        print(f"{indent}position == {n} -> return 1")
        return 1

    if position > n:
        print(f"{indent}position > {n} -> return 0")
        return 0

    one_step = dfs(position + 1, depth + 1)
    two_step = dfs(position + 2, depth + 1)

    result = one_step + two_step

    print(
        f"{indent}dfs({position}) = "
        f"dfs({position + 1}) {one_step} + "
        f"dfs({position + 2}) {two_step} "
        f"= {result}"
    )

    return result


print("result:", dfs(0))

'''
dfs(0) call
  dfs(1) call
    dfs(2) call
      dfs(3) call
        dfs(4) call
        position == 4 -> return 1
        dfs(5) call
        position > 4 -> return 0
      dfs(3) = dfs(4) 1 + dfs(5) 0 = 1
      dfs(4) call
      position == 4 -> return 1
    dfs(2) = dfs(3) 1 + dfs(4) 1 = 2
    dfs(3) call
      dfs(4) call
      position == 4 -> return 1
      dfs(5) call
      position > 4 -> return 0
    dfs(3) = dfs(4) 1 + dfs(5) 0 = 1
  dfs(1) = dfs(2) 2 + dfs(3) 1 = 3
  dfs(2) call
    dfs(3) call
      dfs(4) call
      position == 4 -> return 1
      dfs(5) call
      position > 4 -> return 0
    dfs(3) = dfs(4) 1 + dfs(5) 0 = 1
    dfs(4) call
    position == 4 -> return 1
  dfs(2) = dfs(3) 1 + dfs(4) 1 = 2
dfs(0) = dfs(1) 3 + dfs(2) 2 = 5
result: 5
'''

'''
dfs(4) = 1
dfs(5) = 0

dfs(3) = dfs(4) + dfs(5)
       = 1 + 0
       = 1

dfs(2) = dfs(3) + dfs(4)
       = 1 + 1
       = 2

dfs(1) = dfs(2) + dfs(3)
       = 2 + 1
       = 3

dfs(0) = dfs(1) + dfs(2)
       = 3 + 2
       = 5
'''