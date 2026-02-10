from collections import deque

def math_operations(*args,**kwargs):
    operarators={
        "a":lambda x,y:x+y,
        "s":lambda x,y:x-y,
        "d":lambda x,y:x/y if y!=0 else x,
        "m":lambda x,y:x*y
    }
    args=deque(args)
    keys=deque(kwargs.keys())
    while args:
        cur_num=args.popleft()
        k=keys[0]
        kwargs[k]=operarators[k](kwargs[k],cur_num)
        keys.rotate(-1)
    sorted_dict=sorted(kwargs.items(),key=lambda kvp:(-kvp[1],kvp[0]))
    return "\n".join(f"{k}: {v:.1f}" for k,v in sorted_dict)

print(math_operations(2.1, 12.56, 0.0, -3.899, 6.0, -20.65, a=1, s=7, d=33, m=15))
print(math_operations(-1.0, 0.5, 1.6, 0.5, 6.1, -2.8, 80.0, a=0, s=(-2.3), d=0, m=0))
print(math_operations(6.0, a=0, s=0, d=5, m=0))
