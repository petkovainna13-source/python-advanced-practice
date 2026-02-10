r,c=[int(el) for el in input().split(", ")]
m=[[int(el) for el in input().split(", ")] for _ in range(r)]

from math import inf
max_sum=-float(inf)
max_index=(0,0)
for i in range(r-1):
    for j in range(c-1):
        cur_sum=m[i][j] + m[i + 1][j] + m[i][j + 1] + m[i + 1][j + 1]
        if cur_sum>max_sum:
            max_sum=cur_sum
            max_index=(i,j)
row,col=max_index
print(m[row][col], m[row][col + 1])
print(m[row + 1][col], m[row + 1][col + 1])

print(max_sum)