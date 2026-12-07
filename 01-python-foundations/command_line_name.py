import sys
#check for error
if len(sys.argv) < 2:
    sys.exit("too few arguments")
elif len(sys.argv) > 2:
    sys.exit("too many argument") 
#print name tags
print("hello, my name is ", sys.argv[1])
