def even_odd_filter(**kwargs):
    for k,v in kwargs.items():
        if k=="odd":
            kwargs[k]=list(filter(lambda x:x%2!=0,v))
        elif k=="even":
            kwargs[k]=list(filter(lambda x:x%2==0,v))
    return dict(sorted(kwargs.items(),key=lambda x:-len(x[1])))


print(even_odd_filter(
    odd=[1, 2, 3, 4, 10, 5],
    even=[3, 4, 5, 7, 10, 2, 5, 5, 2],
))
print(even_odd_filter(
    odd=[2, 2, 30, 44, 10, 5],
))
