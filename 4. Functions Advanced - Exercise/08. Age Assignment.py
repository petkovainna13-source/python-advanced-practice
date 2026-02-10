def age_assignment(*args,**kwargs):
    result=""
    for person in sorted(args):
        for k,v in kwargs.items():
            if person[0]==k:
                result+=f"{person} is {v} years old.\n"
    return result

print(age_assignment("Peter", "George", G=26, P=19))
print(age_assignment("Amy", "Bill", "Willy", W=36, A=22, B=61))
