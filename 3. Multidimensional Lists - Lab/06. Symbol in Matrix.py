s=int(input())
m=[list(input()) for _ in range(s)]
symbol=input()

for i in range(s):
    for j in range(s):
        if m[i][j]==symbol:
            print(f"({i}, {j})")
            exit()
print(f"{symbol} does not occur in the matrix")