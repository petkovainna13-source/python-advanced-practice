commands=int(input())
from collections import deque
stack=deque()
for _ in range(commands):
    command=input().split()

    if command[0]=="1":
        stack.appendleft(int(command[1]))
    elif command[0]=="2":
        if stack:
            stack.popleft()
    elif command[0] == "3":
        if stack:
            print(max(stack))
    elif command[0] == "4":
        if stack:
            print(min(stack))

print(", ".join(map(str,stack)))