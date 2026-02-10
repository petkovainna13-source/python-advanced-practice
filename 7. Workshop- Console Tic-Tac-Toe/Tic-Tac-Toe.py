def horizontal_win(matrix,sign,p_row):
    if matrix[p_row].count(sign)==3:
        return True
    return False

def vertical_win(matrix,sign,p_col):
    matches=0
    for i in range(3):
        if matrix[i][p_col]==sign: matches+=1
    if matches==3:
        return True
    return False

def main_diagonal_winner(matrix,sign):
    matches=0
    for i in range(3):
        if matrix[i][i]==sign:
            matches+=1
    if matches==3:
        return True
    return False

def secondary_diagonal_winner(matrix,sign):
    matches=0
    for i in range(3):
        if matrix[i][2-i]==sign:
            matches+=1
    if matches==3:
        return True
    return False

def winner_check(matrix,sign,p_row,p_col):
    return (horizontal_win(matrix, sign, p_row) or
            vertical_win(matrix, sign, p_col) or
            main_diagonal_winner(matrix, sign) or
            secondary_diagonal_winner(matrix, sign))


board=[[" "," "," "] for _ in range(3)]
player_one=input("Player one name: ")
player_two=input("Player two name: ")

player_one_sign=input(f"{player_one} choose between X and O: ").upper()

while player_one_sign!="X" and player_one_sign!="O":
    print("Please enter a valid sign!")
    player_one_sign = input(f"{player_one} choose between X and O: ").upper()

player_two_sign="O" if player_one_sign=="X" else "X"

print("This is the numeration of the board:")
print(["|1|","|2|","|3|"])
print(["|4|","|5|","|6|"])
print(["|7|","|8|","|9|"])

pos_indx={
    1:(0,0),2: (0, 1),3: (0, 2),
    4: (1, 0),5: (1, 1),6: (1, 2),
    7: (2, 0),8: (2, 1),9: (2, 2),

}

print(f"{player_one} starts first!")

current_player=player_one
turn=1

while True:
    if turn>9:
        print("No winner :(")
        break

    current_player=player_one if turn%2!=0 else player_two
    current_sign=player_one_sign if current_player==player_one else player_two_sign

    try:
        position=int(input(f"{current_player} choose a free position between 1 and 9: "))
    except ValueError:
        print("Please enter a valid number between 1 and 9!: ")
        continue
    if not (1<=position<=9):
        print("Please enter a valid number between 1 and 9!: ")
        continue

    pos_r,pos_col=pos_indx[position]
    if board[pos_r][pos_col]!=" ":
        print("Please enter a number of a free cell!")
        continue
    board[pos_r][pos_col]=current_sign

    turn+=1
    for row in board:
        print(f"| {' | '.join(row)} |")

    if turn>=6:
        if winner_check(board,current_sign,pos_r,pos_col):
            print(f"{current_player} is a winner!")
            break
