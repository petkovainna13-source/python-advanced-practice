rows,cols=[int(el) for el in input().split()]

matrix=[]
p_row,p_col=0,0
bunnies=set()

for row in range(rows):
    matrix.append(list(input()))
    for col in range(cols):
        if matrix[row][col]=="P":
            p_row,p_col=row,col
        elif matrix[row][col]=="B":
            bunnies.add((row,col))

moves=list(input())

directions={
    "U": (-1, 0),
    "L": (0, -1),"R": (0, 1),
    "D": (1, 0)
}

has_won=False
is_dead=False

def bunny_explosion(total_bunnies,matrix):
    new_bunnies=set()
    for bunny_row,bunny_col in total_bunnies:
        for row_move,col_move in directions.values():
            if 0 <= bunny_row+row_move < rows and 0 <= bunny_col+col_move < cols:
                matrix[bunny_row+row_move][bunny_col+col_move]="B"
                new_bunnies.add((bunny_row+row_move,bunny_col+col_move))
    total_bunnies.update(new_bunnies)

for move in moves:
    row_move,col_move=directions[move]
    new_p_row,new_p_col=p_row+row_move,p_col+col_move

    matrix[p_row][p_col] = "."

    if not (0<=new_p_row<rows and 0<=new_p_col<cols):
        has_won=True
        bunny_explosion(bunnies,matrix)
        break

    p_row,p_col=new_p_row,new_p_col

    if (p_row,p_col) in bunnies:
        is_dead=True
        bunny_explosion(bunnies, matrix)
        break

    matrix[p_row][p_col]="P"
    bunny_explosion(bunnies, matrix)

    if (p_row,p_col) in bunnies:
        is_dead=True
        break

[print(*row,sep="") for row in matrix]
if has_won:
    print(f"won: {p_row} {p_col}")
else:
    print(f"dead: {p_row} {p_col}")
