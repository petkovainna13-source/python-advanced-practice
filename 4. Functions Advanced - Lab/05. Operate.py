from functools import reduce

def operate(operator,*args):
    actions={
        "+": lambda a,b:a+b,
        "-": lambda a, b: a - b,
        "*": lambda a, b: a * b,
        "/": lambda a, b: a / b
    }

    return reduce(actions[operator],args)

print(operate("+", 1, 2, 3))
print(operate("*", 3, 4))
