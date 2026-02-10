# from collections import deque
#
# par=deque(input())
#
# while par:
#     if (par[0]=="(" and par[-1]==")") or (par[0]=="[" and par[-1]=="]") or (par[0]=="{" and par[-1]=="}"):
#         par.popleft()
#         par.pop()
#         continue
#     else:
#         print("NO")
#         break
#
# if len(par)==0:
#     print("YES")

expression=input()

par={"(":")","[":"]","{":"}"}
stack=[]

for char in expression:
    if char in par:
        stack.append(char)
    elif char in par.values():
        if not stack:
            print("NO")
            break
        last_opening=stack.pop()
        if par[last_opening]!=char:
            print("NO")
            break
else:
    if stack:
        print("NO")
    else:
        print("YES")