def fill_the_box(h,l,w,*args):
    v=h*l*w
    cubes=0
    for arg in args:
        if arg=="Finish":
            break
        cubes+=arg
    if v>cubes:
        return f"There is free space in the box. You could put {v-cubes} more cubes."
    return f"No more free space! You have {cubes-v} more cubes."



print(fill_the_box(2, 8, 2, 2, 1, 7, 3, 1, 5, "Finish"))
print(fill_the_box(5, 5, 2, 40, 11, 7, 3, 1, 5, "Finish"))
print(fill_the_box(10, 10, 10, 40, "Finish", 2, 15, 30))
