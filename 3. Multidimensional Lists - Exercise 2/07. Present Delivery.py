presents=int(input())
s=int(input())

m=[]
nice_kids=0
for r in range(s):
    m.append(input().split())
    for c in range(s):
        if m[r][c]=="S":
            santa=[r,c]
        if m[r][c] == "V":
            nice_kids+=1

directions = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}
gifted_nice_kids=0

while True:
    command=input()

    if command=="Christmas morning":
        break

    rm, cm = directions[command]
    nr, nc = santa[0] + rm, santa[1] + cm

    if 0 <= nr < s and 0 <= nc < s:
        m[santa[0]][santa[1]] = "-"

        if m[nr][nc]=="V":
            presents-=1
            gifted_nice_kids+=1

        elif m[nr][nc]=="C":
            for nrm,ncm in directions.values():
                cr,cc=nr+nrm,nc+ncm
                if m[cr][cc] in ["V","X"] and presents>0:
                    if m[cr][cc]=="V":
                        gifted_nice_kids+=1
                    m[cr][cc]="-"
                    presents-=1
        santa=[nr,nc]
        m[nr][nc] = "S"
    if presents <= 0:
        break
if presents<=0 and nice_kids-gifted_nice_kids>0:
    print("Santa ran out of presents!")

[print(*row) for row in m]

if nice_kids-gifted_nice_kids==0:
    print(f"Good job, Santa! {gifted_nice_kids} happy nice kid/s.")
else:
   print(f"No presents for {nice_kids-gifted_nice_kids} nice kid/s.")
