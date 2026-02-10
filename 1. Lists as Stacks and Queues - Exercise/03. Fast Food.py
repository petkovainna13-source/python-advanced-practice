quantity_of_food=int(input())

from collections import deque

orders=deque(input().split())

print(max(orders,key=int))

while orders:
    order=int(orders[0])
    if quantity_of_food>=order:
        orders.popleft()
        quantity_of_food-=order
    else:
        break

if len(orders):
    print(f"Orders left: {' '.join(orders)}")
else:
    print("Orders complete")