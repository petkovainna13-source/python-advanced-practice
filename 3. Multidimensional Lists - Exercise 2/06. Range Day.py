SIZE=5

m=[]
total_targets=0

for r in range(SIZE):
    m.append(input().split())
    for c in range(SIZE):
        if m[r][c]=="A":
            my_position=[r,c]
        elif m[r][c]=="x":
            total_targets+=1

directions = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}
shot_targets=[]

for _ in range(int(input())):
    command=input().split()
    action,direction=command[0],command[1]
    rm, cm = directions[direction]

    if action=="move":
        moves=int(command[2])
        nr,nc=my_position[0]+rm*moves,my_position[1]+cm*moves
        if 0 <= nr < SIZE and 0 <= nc < SIZE and m[nr][nc] == ".":
            m[my_position[0]][my_position[1]]="."
            m[nr][nc]="A"
            my_position=[nr,nc]

    elif action=="shoot":
        nr, nc = my_position[0] + rm, my_position[1] + cm
        while 0 <= nr < SIZE and 0 <= nc < SIZE:
            if m[nr][nc]=="x":
                m[nr][nc]="."
                total_targets-=1
                shot_targets.append([nr,nc])
                break
            nr+=rm
            nc+=cm
    if total_targets == 0:
        break

if total_targets == 0:
    print(f"Training completed! All {len(shot_targets)} targets hit.")
else:
    print(f"Training not completed! {total_targets} targets left.")

for target in shot_targets:
    print(target)