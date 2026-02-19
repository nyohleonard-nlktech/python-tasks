import re

email = input("what your email: ").strip()

if re.search(r"^\w+@\w+\.edu$",email,re.IGNORECASE):
    print("valid")
else:
    print("invalid")    


