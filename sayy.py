import sys

from saying import hello

if len(sys.argv) ==2:
    hello(sys.argv[1])
    names = []

for _ in range(3):
   
    names.append(input("what is your name: "))
for name in sorted(names):
    print(f"hello , {name}")
