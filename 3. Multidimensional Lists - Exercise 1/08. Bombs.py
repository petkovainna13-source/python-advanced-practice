s=int(input())
m=[[int(el) for el in input().split()] for _ in range(s)]

indexes=input().split()

direction={
    "dul":(-1,-1),"u": (-1, 0),"dur": (-1, 1),
    "r": (0, -1),"l": (0, 1),
    "ddl": (1, -1),"d": (1, 0),"ddr": (1, 1)
}

for bomb in indexes:
    r,c=map(int,bomb.split(","))
    if m[r][c]>0:
        for row_move,col_move in direction.values():
            if 0<=r+row_move<s and 0<=c+col_move<s:
                if m[r+row_move][c+col_move]>0:
                    m[r+row_move][c+col_move]-=m[r][c]
        m[r][c]=0

alive_cells=0
sum_of_cells=0
for rs in range(s):
    for cs in range(s):
        if m[rs][cs]>0:
            alive_cells+=1
            sum_of_cells+=m[rs][cs]


print(f"Alive cells: {alive_cells}")
print(f"Sum: {sum_of_cells}")
[print(*row,sep=" ") for row in m]


