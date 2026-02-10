rows=int(input())

m=[[int(el) for el in input().split()] for _ in range(rows)]


while True:
    command=input().split()

    if command[0]=="END":
        break

    action,row,col,value=command[0],int(command[1]),int(command[2]),int(command[3])

    if not ((0<=row<rows) and (0<=col<len(m[0]))):
        print("Invalid coordinates")
    else:
        if action=="Add":
            m[row][col]+=value
        elif action=="Subtract":
            m[row][col] -= value

[print(*row) for row in m]
