honey_making={
    "+":lambda b,n:abs(b+n),
    "-": lambda b, n: abs(b - n),
    "*": lambda b, n: abs(b * n),
    "/": lambda b, n: abs(b / n) if n!=0 else 0,

}

from collections import deque

bees=deque(int(el) for el in input().split())
nectars=[int(el) for el in input().split()]
symbols=deque(input().split())

honey=0

while bees and nectars:

    if nectars[-1]<bees[0]:
        while nectars and nectars[-1]<bees[0]:
            nectar=nectars.pop()
        if not nectars:
            break
    nectar = nectars.pop()
    bee = bees.popleft()
    honey+=honey_making[symbols.popleft()](bee,nectar)

print(f"Total honey made: {honey}")
if bees:
    print(f"Bees left: {', '.join(map(str,bees))}")
if nectars:
    print(f"Nectar left: {', '.join(map(str,nectars))}")