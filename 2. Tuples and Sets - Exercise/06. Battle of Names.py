even_set=set()
odd_set=set()

for row in range(1,1+int(input())):
    name=input()
    char_sum=0
    for char in name:
       char_sum+=ord(char)
    result=char_sum//row
    if result%2==0:
        even_set.add(result)
    else:
        odd_set.add(result)

even_set_sum=sum(even_set)
odd_set_sum=sum(odd_set)

if even_set_sum==odd_set_sum:
    print(*odd_set.union(even_set),sep=", ")
elif odd_set_sum>even_set_sum:
    print(*odd_set.difference(even_set), sep=", ")
else:
    print(*odd_set.symmetric_difference(even_set), sep=", ")