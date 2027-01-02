a=int(input("Enter a number: "))
if a%2==0:
    print("The number is even")
else:
    print("The number is odd")


#OR 
#DSA METHOD

def solve(n):
    return "even" if n%2==0 else "odd"

import json
print(json.dumps(solve(*json.loads(input())), ensure_ascii=False))

#MAKE SURE THE RESULT INPUT YOU HAVE TO BE ARRAY LIKE [2] OR [3] OTHERWISE IT WILL GIVE ERROR