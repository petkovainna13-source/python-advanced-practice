longest=set()

for _ in range(int(input())):
    first,second=input().split("-")
    f_first,f_last=map(int,first.split(","))
    s_first, s_last = map(int,second.split(","))

    first_set=set(range(f_first,f_last+1))
    second_set = set(range(s_first, s_last + 1))

    if len(first_set.intersection(second_set))>len(longest):
        longest=first_set.intersection(second_set)

print(f"Longest intersection is {list(longest)} with length {len(longest)}")
