# from collections import deque
# robots=deque(input().split(";"))
#
# time=[int(x) for x in input().split(":")]
# products=deque()
#
# while True:
#     product=input()
#     if product=="End":
#         break
#     else:
#         products.append(product)
#
# initial_products=0
# passed_seconds=0
# while products:
#     passed_seconds+=1
#     if time[2] < 59:
#         time[2] += 1
#     else:
#         time[2] = 0
#         if time[1] < 59:
#             time[1] += 1
#         else:
#             time[1] = 0
#             time[0] += 1
#     if initial_products<len(robots):
#         product=products.popleft()
#         robot_speed=robots[0].split("-")
#         robot,speed=robot_speed[0],robot_speed[1]
#         print(f"{robot} - {product} {time}")
#         robots.rotate(-1)
#         initial_products+=1
#
#     else:
#         taken_product=False
#         for el in robots:
#             robot_speed = robots[0].split("-")
#             robot, speed = robot_speed[0], int(robot_speed[1])
#             if passed_seconds%speed==0:
#                 print(f"{robot} - {product} {time}")
#                 taken_product=True
#                 break
#         if not taken_product:

robots=[]
for item in input().split(";"):
    name,time=item.split("-")
    robots.append({
        "name": name,
        "process": int(time),
        "busy": 0
    })

initial_time=[int(x) for x in input().split(":")]
current_time=3600*initial_time[0]+60*initial_time[1]+initial_time[2]

from collections import deque
products=deque()
while True:
    product=input()
    if product=="End":
        break
    else:
        products.append(product)

while products:
    current_time+=1
    current_product=products.popleft()
    assigned=False
    for robot in robots:
        if robot["busy"]==0 and not assigned:
            robot["busy"]=robot["process"]-1
            print(f"{robot['name']} - {current_product} "
                  f"[{(current_time//3600)%24:02d}:{(current_time%3600)//60:02d}:{current_time%60:02d}]")
            assigned = True
        else:
            if robot["busy"]>0:
                robot["busy"]-=1
    if not assigned:
        products.append(current_product)




