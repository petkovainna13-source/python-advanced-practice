s=int(input())

m=[]

directions={
    (-1, 0): 'up',
    (1, 0): 'down',
    (0, -1): 'left',
    (0, 1): 'right'
}

for r in range(s):
    m.append(input().split())
    for c in range(s):
        if m[r][c]=="B":
            bunny=[r,c]

direction=""
egg_positions=[]
max_eggs=-float("inf")

for rm,cm in directions.keys():

    curr_egg_positions=[]
    cur_max_eggs=0

    nr, nc = bunny[0] + rm, bunny[1] + cm
    while True:
        if not (0<=nr<s and 0<=nc<s):
            break
        if m[nr][nc]=="X":
            break
        cur_max_eggs+=int(m[nr][nc])
        curr_egg_positions.append([nr,nc])
        nr, nc = nr + rm, nc + cm

    if cur_max_eggs>max_eggs and curr_egg_positions:
        max_eggs=cur_max_eggs
        egg_positions=curr_egg_positions
        direction=directions[rm,cm]

print(direction)
[print(el) for el in egg_positions]
print(max_eggs)