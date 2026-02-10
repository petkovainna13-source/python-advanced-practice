def validator(r1,c1,r2,c2,rows,cols):
    return 0<=r1<rows and 0<=r2<rows and 0<=c1<cols and 0<=c2<cols

row,col=[int(i) for i in input().split()]

matrix=[[el for el in input().split()] for _ in range(row)]

while True:
    command=input().split()

    if command[0]=="END":
        break

    if command[0]!="swap" or len(command[1:])!=4:
        print("Invalid input!")
    else:
        r1,c1,r2,c2=[int(el) for el in command[1:]]
        if not validator( r1,c1,r2,c2,row,col):
            print("Invalid input!")
        else:
            matrix[r1][c1],matrix[r2][c2]=matrix[r2][c2],matrix[r1][c1]
            [print(*row) for row in matrix]