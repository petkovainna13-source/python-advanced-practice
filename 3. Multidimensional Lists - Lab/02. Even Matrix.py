r=int(input())

print([[int(el) for el in input().split(", ") if int(el)%2==0] for row in range(r)])
