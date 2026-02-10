s=int(input())

m=[]

for r in range(s):
    m.append(input().split())
    for c in range(s):
        if m[r][c]=="A":
            alice=[r,c]

directions = {
    "up": (-1, 0),
    "down": (1, 0),
    "left": (0, -1),
    "right": (0, 1)
}

collected_tea=0
m[alice[0]][alice[1]]="*"

while True:
    command=input()
    rm,cm=directions[command]
    nr,nc=alice[0]+rm,alice[1]+cm

    if not (0<=nr<s and 0<=nc<s):
        print("Alice didn't make it to the tea party.")
        break

    if m[nr][nc]=="R":
        m[nr][nc] = "*"
        print("Alice didn't make it to the tea party.")
        break
    if m[nr][nc].isdigit():
        collected_tea+=int(m[nr][nc])
        m[nr][nc] = "*"
        if collected_tea>=10:
            print("She did it! She went to the party.")
            break
    if m[nr][nc] ==".":
        m[nr][nc]="*"

    alice=[nr,nc]

[print(*r) for r in m]