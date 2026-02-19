import argparse

parser = argparse.ArgumentParser(description="meow like a cat, ")
parser.add_argument("-n", default=1,help="numbers of times to meow",type=int)
args = parser.parse_args()

for i in range(args.n):
    print("meows")