s=int(input())

m=[]

knights=[]

moves=[
    (-2, 1), (-1, 2),
    (1, 2), (2, 1),
    (2, -1), (1, -2),
    (-1, -2), (-2, -1)
]
for r in range(s):
    elements=list(input())
    m.append(elements)

    for i in range(len(elements)):
        if elements[i]=="K":
            knights.append([r,i])

removed_knights=0

while True:
    max_attack=0
    max_knight=[]
    for knight in knights:
        kr,kc=knight
        attacks=0
        for rm,cm in moves:
            nr,nc=kr+rm,kc+cm
            if 0<=nr<s and 0<=nc<s:
                if m[nr][nc]=="K":
                    attacks+=1
        if attacks>max_attack:
            max_attack=attacks
            max_knight=[kr,kc]
    if max_attack==0:
        break
    else:
        m[max_knight[0]][max_knight[1]]="0"
        knights.remove(max_knight)
        removed_knights+=1

print(removed_knights)


