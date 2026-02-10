cars=set()

for _ in range (int(input())):
    command=input().split(", ")
    direction,car=command[0],command[1]

    if direction=="IN":
        cars.add(car)
    elif direction=="OUT":
        cars.remove(car)
if cars:
    print(*cars,sep="\n")
else:
    print("Parking Lot is Empty")