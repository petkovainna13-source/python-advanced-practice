petrol_pumps=int(input())
from collections import deque
pump_info=deque()
for _ in range(petrol_pumps):
    cur_fuel,cur_dist=input().split()
    pump_info.append({"fuel":int(cur_fuel), "dist":int(cur_dist)})

start_position=0
stops=0

while stops<petrol_pumps:
    gas=0
    for i in range(petrol_pumps):
        gas+=pump_info[i]["fuel"]
        dist=pump_info[i]["dist"]
        if gas<dist:
            pump_info.rotate(-1)
            start_position+=1
            stops=0
            break
        gas-=dist
        stops+=1

print(start_position)

# possible_order=pump_info
# for el in range(petrol_pumps):
#     el_info=possible_order[0].split()
#     gas,distance=int(el_info[0]),int(el_info[1])
#
#     if distance>gas:
#         possible_order.rotate(-1)
#
#     else:
#         print(count)
#         break
