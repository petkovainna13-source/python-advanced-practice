n=int(input())
info={}
for _ in range(n):
    student,grade=input().split()
    if student not in info:
        info[student]=[]
    info[student].append(float(grade))

for name,grades in info.items():
    average_grade=sum(grades)/len(grades)
    print(f"{name} -> {' '.join([f'{(el):.2f}' for el in grades])} (avg: {average_grade:.2f})")
