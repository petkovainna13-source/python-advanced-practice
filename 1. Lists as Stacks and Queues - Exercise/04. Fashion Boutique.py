from collections import deque

clothes=input().split()
capacity=int(input())
racks=1
current_rack=capacity
while clothes:
    current_cloth=int(clothes.pop())
    if current_rack-current_cloth>=0:
        current_rack-=current_cloth
    elif current_rack-current_cloth<0:
        racks+=1
        current_rack = capacity
        current_rack -= current_cloth
print(racks)