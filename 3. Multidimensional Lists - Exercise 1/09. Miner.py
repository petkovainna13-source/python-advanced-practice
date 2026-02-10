s=int(input())
commands=input().split()

m=[]

directions={
    "up": (-1, 0),
    "left": (0, -1),"right": (0, 1),
    "down": (1, 0)
}

total_coal=0

for row in range(s):
    elements=input().split()
    for el in elements:
        if el=="c":
            total_coal+=1
        elif el=="s":
            miner_position=[row,elements.index(el)]
    m.append(elements)


for command in commands:
    row_move,col_move=directions[command]
    new_row,new_col=miner_position[0]+row_move,miner_position[1]+col_move
    if 0<=new_row<s and 0<=new_col<s:
        if m[new_row][new_col]=="e":
            print(f"Game over! ({miner_position[0]+row_move}, {miner_position[1]+col_move})")
            exit()
        elif m[new_row][new_col]=="c":
            total_coal-=1
        m[new_row][new_col] = "s"
        m[miner_position[0]][miner_position[1]]="*"
        miner_position = [new_row, new_col]
        if total_coal==0:
            print(f"You collected all coal! ({new_row}, {new_col})")
            exit()


print(f"{total_coal} pieces of coal left. ({new_row}, {new_col})")
