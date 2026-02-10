water=int(input())

from collections import deque

queue=deque()

while True:
    command=input()

    if command=="Start":
        break
    else:
        queue.append(command)

while True:
    command=input()

    if command=="End":
        print(f"{water} liters left")
        break
    elif command.startswith("refill"):
        water+=int(command.split()[1])
    else:
        if int(command)<=water:
            print(f"{queue.popleft()} got water" )
            water-=int(command)
        else:
            print(f"{queue.popleft()} must wait")
