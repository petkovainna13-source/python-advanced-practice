nums=list(map(int,input().split()))

def separator(*args):
    positive=0
    negative=0
    for num in args:
        if num>0:
            positive+=num
        else:
            negative+=num
    if abs(negative)>positive:
        statement="The negatives are stronger than the positives"
    else:
        statement="The positives are stronger than the negatives"
    print(f"{negative}\n{positive}\n{statement}")

separator(*nums)