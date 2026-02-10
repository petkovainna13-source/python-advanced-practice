row,col=[int(el) for el in input().split()]

matrix=[[el for el in input().split()] for _ in range(row)]

square_m=0

for r in range(row-1):
    for c in range(col-1):
        if matrix[r][c]==matrix[r+1][c]==matrix[r][c+1]==matrix[r+1][c+1]:
            square_m+=1

print(square_m)