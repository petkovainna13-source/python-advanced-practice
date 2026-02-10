r,c=[int(el) for el in input().split(", ")]
m=[[int(el) for el in input().split(" ")] for _ in range(r)]

for col_index in range(c):
    col_sum=0
    for row_index in range(r):
        col_sum+=m[row_index][col_index]

    print(col_sum)
