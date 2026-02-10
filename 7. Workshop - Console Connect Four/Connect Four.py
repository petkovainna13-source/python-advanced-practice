ROWS=15
COLS=15

player_1=input(f"Player 1, please choose a name: ")
player_2=input(f"Player 2, please choose a name: ")
print()
EMPTY = "♢"
player_1_sign="♥"
player_2_sign="♣"


def create_board(rows,cols):
    return [[EMPTY for _ in range(cols)] for _ in range(rows)]

def check_horizontal_win(matrix,row,col,sign):
    matches=1
    right_col=col+1
    left_col=col-1
    while right_col<=COLS-1:
        if matrix[row][right_col]==sign:
            matches+=1
        else:
            break
        right_col+=1
    while left_col>=0:
        if matrix[row][left_col]==sign:
            matches+=1
        else:
            break
        left_col-=1
    return matches>=4


def check_vertical_win(matrix,row,col,sign):
    matches = 1
    down_row = row + 1
    up_row = row - 1
    while down_row <= ROWS - 1:
        if matrix[down_row][ col] == sign:
            matches += 1
        else:
            break
        down_row += 1
    while up_row >= 0:
        if matrix[up_row][ col] == sign:
            matches += 1
        else:
            break
        up_row -= 1
    return matches >= 4

def check_main_diagonal_win(matrix,row,col,sign):
    matches=1
    up_row,up_col=row-1,col-1
    down_row, down_col = row + 1, col + 1
    while up_row<=0 and up_col<=0:
        if matrix[up_row][ up_col] == sign:
            matches += 1
        else:
            break
        up_row -= 1
        up_col-=1
    while down_row<=ROWS - 1 and down_col<=COLS - 1:
        if matrix[down_row][ down_col] == sign:
            matches += 1
        else:
            break
        down_row += 1
        down_col+=1
    return matches >= 4

def check_sec_diagonal_win(matrix,row,col,sign):
    matches=1
    up_row,down_col=row-1,col+1
    down_row, up_col = row + 1, col - 1
    while up_row<=0 and down_col<=COLS - 1:
        if matrix[up_row][ down_col] == sign:
            matches += 1
        else:
            break
        up_row -= 1
        down_col+=1
    while down_row<=ROWS - 1 and up_col<=0:
        if matrix[down_row][up_col] == sign:
            matches += 1
        else:
            break
        down_row += 1
        up_col-=1
    return matches >= 4

def check_for_winner(matrix,row,col,sign):
    return (check_horizontal_win(matrix,row,col,sign) or
            check_vertical_win(matrix,row,col,sign) or
            check_main_diagonal_win(matrix,row,col,sign) or
            check_sec_diagonal_win(matrix,row,col,sign))


board=create_board(ROWS,COLS)

current_player=player_1
current_player_sign=player_1_sign
turns=1

print("This is the board:")
[print(*r) for r in board]
print()

while True:
    if turns>ROWS*COLS:
        print("Game over! No winner :(")
        break
    try:
        column=int(input(f"{current_player}'s turn! Please choose a column: "))-1
        if not (0<=column<=COLS-1):
            print(f"{current_player} please choose a valid column number")
            continue
        if board[0][column]!=EMPTY:
            print(f"{current_player} please choose a free column")
            continue
    except(ValueError):
        print(f"{current_player} please choose a valid column number")
        continue

    for row in range(ROWS-1,-1,-1):
        if board[row][column] not in f"{player_1_sign}{player_2_sign}":
            board[row][column]=current_player_sign
            current_row=row
            break
    for r in board:
        print(" ".join(r))
    print()

    if turns>=7:
        if check_for_winner(board,current_row,column,current_player_sign):
            print(f"Congrats! {current_player} wins!")
            break

    current_player=player_2 if current_player==player_1 else player_1
    current_player_sign = player_2_sign if current_player_sign == player_1_sign else player_1_sign
    turns+=1

