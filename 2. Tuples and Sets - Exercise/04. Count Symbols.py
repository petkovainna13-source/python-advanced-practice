text=input()
char=set()

for ch in text:
    char.add(ch)

for ch in sorted(char):
    print(f"{ch}: {text.count(ch)} time/s")