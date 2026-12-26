'''a=7     #hear first condition is true so it checks inside (if).first if condition is false it dont go to inside block 
b=5
if a>b:
    print("a is greater")
    if a<b:
        print("b is greater")'''
        
'''a=7 # hear first condion is false so it does not go to inside block. so code executes but it doesn't print anything
b=5
if a<b:
    print("a is greater")
    if a>b:
        print("b is greater")'''

'''a=7   #hear 2nd if condition is false so exact below the 2nd if write else block.so if condition doesn't execute it goes to the else block
b=8
if a<b:
    print("true")
    if a>b:
        print("false")
    else:
        print("else block")'''

'''a=7   # hear first if condition is false. hear we write else exact down from first if block
b=8
if a>b:
    print("true")
    if a<b:
        print("false")
    else:
        print("else block")
else:
    print("final else")'''


'''a=7   # hear 2nd if condition is false and then elif condition works
b=8
if a<b:
    print("true")
    if a==b:
        print("false")
    elif a!=b:
        print("not equal")
    else:
        print("else block")
else:
    print("final else")'''


'''user_name=input("enter username:").lower()
password=int(input("enter password:"))

if user_name=="pooja":
    if password==1234:
        print("login successful")
    else:
        print("invalid password")
else:
    print("invalid user_id")'''

               

















