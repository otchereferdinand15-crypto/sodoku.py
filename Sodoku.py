def solve(b):
    i = b.find('0')
    if i < 0:
        return b
    r, c = divmod(i, 9)
    used = {b[j] for j in range(81)
            if j // 9 == r or j % 9 == c
            or (j // 27 == r // 3 and j % 9 // 3 == c // 3)}
    for d in '123456789':
        if d not in used:
            s = solve(b[:i] + d + b[i+1:])
            if s:
                return s

puzzle = ("530070000600195000098000060800060003"
          "400803001700020006060000280000419005000080079")
print(solve(puzzle))
