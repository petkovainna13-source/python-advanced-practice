vip=set()
regular=set()

for _ in range(int(input())):
    guest=input()

    if guest[0].isdigit():
        vip.add(guest)
    else:
        regular.add(guest)

while True:
    current_guest=input()

    if current_guest=="END":
        break
    else:
        if current_guest in vip:
            vip.remove(current_guest)
        elif current_guest in regular:
            regular.remove(current_guest)

print(len(vip)+len(regular))
if vip:
    print(*sorted(vip),sep="\n")
if regular:
    print(*sorted(regular),sep="\n")