s=int(input())
m=[[int(el) for el in input().split(" ")] for _ in range(s)]
d_sum=0

for i in range(s):
    d_sum+=m[i][i]

print(d_sum)