a=int(input("Enter the first number: "))
if a>0:
    print("The number is positive")
elif a<0:
    print("The number is negative")
else:
    print("The number is zero")

#OR 
#DSA METHOD 

def solve(n):
    return "positive" if n>0 else "negative" if n<0 else "zero"

import json
print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))

#MAKE SURE THE RESULT INPUT YOU HAVE TO BE ARRAY LIKE [1] OR [-1] OR [0] OTHERWISE IT WILL GIVE ERROR