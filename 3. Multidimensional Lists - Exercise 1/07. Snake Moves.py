row, col = [int(el) for el in input().split()]
from collections import deque

string = deque(list(input()))

m = [["" for _ in range(col)] for _ in range(row)]

for r in range(row):
    if r % 2 == 0:
        for c in range(col):
            m[r][c] = string[0]
            string.rotate(-1)
    else:
        for c in range(col - 1, -1, -1):
            m[r][c] = string[0]
            string.rotate(-1)

[print(*row, sep="") for row in m]