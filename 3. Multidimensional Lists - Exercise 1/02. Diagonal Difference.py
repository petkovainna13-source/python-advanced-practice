s=int(input())
m=[[int(el) for el in input().split()] for _ in range(s)]

primary=[]
secondary=[]

for i in range(s):
    primary.append(m[i][i])
    secondary.append(m[i][-1-i])

print(abs(sum(primary)-sum(secondary)))