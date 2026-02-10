def command(set_one,set_two,action,num):
    if action=="Add First":
            set_one.update(num)
    elif action=="Add Second":
            set_two.update(num)
    elif action=="Remove First":
                set_one.difference_update(num)
    elif action=="Remove Second":
                set_two.difference_update(num)
    elif action=="Check Subset":
        if set_one.issubset(set_two) or set_two.issubset(set_one):
            print("True")
        else:
            print("False")


first_set=set(int(el) for el in input().split())
second_set=set(int(el) for el in input().split())
for _ in range(int(input())):
    cur_command=input().split()
    cur_action=cur_command[0]+" "+cur_command[1]
    cur_num=set(int(el) for el in cur_command[2:])
    command(first_set,second_set,cur_action,cur_num)

print(*sorted(first_set),sep=", ")
print(*sorted(second_set),sep=", ")