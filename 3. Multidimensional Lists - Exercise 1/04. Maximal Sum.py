row,col=[int(i) for i in input().split()]

matrix=[[int(el) for el in input().split()] for _ in range(row)]

sum=-float('inf')
max_index=[]
for r in range(row-2):
    for c in range(col-2):
        cur_sum= 0
        for roww in range(r,r+3):
            for coll in range(c,c+3):
                cur_sum+=matrix[roww][coll]
        if cur_sum>sum:
            sum=cur_sum
            max_index=[r,c]
print(f"Sum = {sum}")
max_matrix=[[matrix[rr][cc] for cc in range(max_index[1],max_index[1]+3)] for rr in range(max_index[0],max_index[0]+3)]
[print(*row) for row in max_matrix]
