r=int(input())
m=[[int(el) for el in input().split(", ")] for _ in range(r)]

print([num for lst in m for num in lst])