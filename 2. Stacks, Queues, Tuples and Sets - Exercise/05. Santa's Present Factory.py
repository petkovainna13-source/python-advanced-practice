from collections import deque

materials=[int(el) for el in input().split()]
magic=deque(int(el) for el in input().split())

presents={
    150:"Doll",
    250:"Wooden train",
    300:"Teddy bear",
    400:"Bicycle",

}
crafted_presents={
    "Doll": 0,
    "Wooden train": 0,
    "Teddy bear": 0,
    "Bicycle": 0,

}
while materials and magic:
    cur_material=materials.pop()
    cur_magic=magic.popleft()

    if cur_magic*cur_material in presents:
        crafted_presents[presents[cur_magic*cur_material]]+=1
    elif cur_magic*cur_material<0:
        materials.append(cur_magic+cur_material)
    elif cur_magic*cur_material>0:
        materials.append(cur_material+15)
    elif cur_magic*cur_material==0:
        if cur_magic==0 and cur_material!=0:
            materials.append(cur_material)
        elif cur_magic!=0 and cur_material==0:
            magic.appendleft(cur_magic)

if ((crafted_presents["Doll"]>0 and crafted_presents["Wooden train"]>0)
        or (crafted_presents["Teddy bear"]>0 and crafted_presents["Bicycle"]>0)):
    print("The presents are crafted! Merry Christmas!")
else:
    print("No presents this Christmas!")

if materials:
    print(f"Materials left: {', '.join(map(str,reversed(materials)))}")
if magic:
    print(f"Magic left: {', '.join(map(str,magic))}")

for item,value in sorted(crafted_presents.items()):
    if value>0:
        print(f"{item}: {value}")
