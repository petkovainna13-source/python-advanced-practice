list=input().split("|")

m=[]

for i in range(len(list)-1,-1,-1):
    row=list[i].split()
    if row:
        m.append(row)


[print(*row,end=" ") for row in m]
