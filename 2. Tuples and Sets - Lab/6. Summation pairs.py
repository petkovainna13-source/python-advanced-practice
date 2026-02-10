import time

numbers=set(int(x) for x in input().split())
target=int(input())

start=time.time()
while numbers:
    last_num=numbers.pop()
    searched_num=target-last_num

    if searched_num in numbers:
        numbers.remove(searched_num)
        print(f"{last_num} + {searched_num} = {target}")

end=time.time()
print(end-start)