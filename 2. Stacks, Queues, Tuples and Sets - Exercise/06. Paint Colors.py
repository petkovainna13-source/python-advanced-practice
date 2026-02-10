from collections import deque

string=deque(input().split())
colours={
    "orange":["red","yellow"],
    "purple":["red","blue"],
    "green":["yellow","blue"]

}
found_colours=[]
while string:
    first_str=string.popleft()
    second_str=string.pop() if string else ""
    for colour in (first_str+second_str,second_str+first_str):
        if colour in colours or any(colour in values for values in colours.values()):
            found_colours.append(colour)
            break
    else:
        if len(first_str)>1:
            string.insert(len(string)//2,first_str[:-1])
        if len(second_str)>1:
            string.insert(len(string)//2,second_str[:-1])

for i in range(len(found_colours)-1, -1, -1):
    col = found_colours[i]
    if col in colours:
        for el in colours[col]:
            if el not in found_colours:
                found_colours.remove(col)
                break

print(found_colours)


