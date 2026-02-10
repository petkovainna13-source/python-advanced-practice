from collections import deque

chocolate=[int(el) for el in input().split(", ")]
milk=deque(int(el) for el in input().split(", "))

milkshakes=0

while milkshakes<5 and chocolate and milk:

    if chocolate[-1] <=0 and milk[0]<=0:
        chocolate.pop()
        milk.popleft()
        continue

    if milk[0] <= 0:
        milk.popleft()
        continue

    if chocolate[-1] <= 0:
        chocolate.pop()
        continue


    cur_choc = chocolate.pop()
    cur_milk = milk.popleft()

    if cur_choc==cur_milk:
        milkshakes+=1
    else:
        milk.append(cur_milk)
        chocolate.append(cur_choc-5)

if milkshakes==5:
    print("Great! You made all the chocolate milkshakes needed!")
else:
    print("Not enough milkshakes.")

if chocolate:
    print(f"Chocolate: {', '.join(map(str,chocolate))}")
else:
    print("Chocolate: empty")

if milk:
    print(f"Milk: {', '.join(map(str,milk))}")
else:
    print("Milk: empty")

