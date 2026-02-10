equasion=input()
parentheses=[]

for i in range(len(equasion)):
    if equasion[i]=="(":
        parentheses.append(i)
    elif equasion[i]==")":
        start_index=parentheses.pop()
        end_index=i
        print(equasion[start_index:end_index+1])
