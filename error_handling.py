#syntax error->compile error
#runtime error->during execution time it will happen
#logical error->error in logic

#error handling
#syntax error

'''for i in range(10):
print(i)
'''
'''
Missing brackets ()
Missing colon :
Incorrect indentation
Missing quotation marks
'''



#runtime error
'''
a=int(input("a value"))
b=int(input("b value"))
print(a//b) #(10/0)->zero division error

'''
'''
ZeroDivisionError
NameError
TypeError
IndexError
KeyError
FileNotFoundError
'''
#logical error
'''a=10
b=20
print(a-b)#the code executes prints -10 but logically it is not posibble to remove 20 from 10
'''
'''
a=3
b=6
if a<b:
    print("true")
'''
'''
a=3
b=6
if a>b:
    print("true")#code executes but it does not print anything 
'''

#exception handling
#try-->instructions from which we are expecting the exceptions
#except-->exception is raised in try block it will be handle by this block
#else-->no exceptions
#finally-->always

#exception handling
'''
while True:
    a=int(input("a value"))  #generally it does not show any errors but when you give float or sttrings
    b=int(input("b value"))   # it shows error cus we given input as int but when you give inputs inside the try block it does not show any error
    try:
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends")
'''


while True:
    
    try:
        a=int(input("a value"))   #hear it does  not show any eroor cuz  it is inside the try block
        b=int(input("b value"))
        c=a//b
        print(c)
    except:
        print("exception is raised")
    else:
        print("no exceptions")
    finally:
        print("program ends")































