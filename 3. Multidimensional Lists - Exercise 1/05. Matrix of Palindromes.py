row,col=[int(i) for i in input().split()]

matrix=[[chr(r)+chr(c+r-97)+chr(r) for c in range(97,col+97)] for r in range(97,row+97)]

[print(*row) for row in matrix]