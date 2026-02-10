r,c=[int(el) for el in input().split(", ")]
m=[]
final_sum=0
for _ in range(r):
    i=[int(el) for el in input().split(", ")]
    m.append(i)
    final_sum+= sum(i)

print(final_sum)
print(m)