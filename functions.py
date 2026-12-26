'''a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):     #hear we just write one func calling the func multiple times based on our requirement but before we written seperate codes 
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)  #calling a func
calculate(100,200)#multiple func '''


'''def calculate(a,b):    
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
    print("the intdiv is",a//b)
    print("the power is",a**b)
    print("the modulus is",a%b)
calculate(10,20)  
calculate(100,200)'''

'''def add(a,b): 
    print(a+b)
add(10,20)'''

'''while True:  #add while loop to continuously run the loop
    def cal():   #do not add attributes when you give run time input
        a=int(input("enter a value:"))
        b=int(input("enter b value:"))
        print(a+b)
    cal()'''

'''def cal():
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    print(a+b)
    cal()   #hear calling a function inside it runs continuously. without using while loop is called recursive function.
cal()'''
'''def fullname():
    fname=input("enter first name:")
    lname=input("enter second name:")
    print((fname+" "+lname).title())

fullname()'''


#print vs return
#print just shows the human user output in a console
#return will terminate the func and gives back a value from the func

'''def mul(a,b):
    return a*b
print(mul(4,5))'''

'''def mul(a,b):
     print(a*b)
mul(4,5)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,3)'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return(c)  #after return c it terminate the func so it doesnt print d and e
    return(d)
    return(e)
print(cal(2,3))'''


'''def cal():  #giving run time input while using return
    a=int(input("enter a value:"))
    b=int(input("enter b value:"))
    return a+b
print(cal())'''


'''options = int(input(''1.add,
                        2.sub,
                        3.mul''))

def cal():
    option = int(input("Enter your option: "))

    if option == 1:
        print("Addition:", a + b)
    elif option == 2:
        print("Subtraction:", a - b)
    elif option == 3:
        print("Multiplication:", a * b)
    else:
        print("Invalid option")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

cal()'''

'''def add():
    print("Addition:", a + b)

def sub():
    print("Subtraction:", a - b)

def mul():
    print("Multiplication:", a * b)

while True:
    option = int(input("""
Choose one option:
1. Add
2. Sub
3. Mul
4. Exit
Enter your choice: """))

    if option == 4:
        print("Thank you!")
        break

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if option == 1:
        add()
    elif option == 2:
        sub()
    elif option == 3:
        mul()
    else:
        print("Invalid option")'''

#keyword and positional arguments
'''def details(id,name,mailid):
    id=10
    name="bhanu"
    mailid="bhanu@gmail.com"
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")'''


'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")#it is not mandatory hear we use this it highlights id name and mail
details(id=20,name="pooja",mailid="bhanu@gmail.com")  #keyword arguments
details(20,"pooja","bhanu@gmail")#positioal arguments
details("pooja","bhanu@gmail",20)#hear it print wrong order because of positional arguments
details(name="bhanu",mailid="bhanu@",id=20)#hear we are mentioning keyword '''

'''def emp_details(name,designation,salary):
    print(name,designation,salary)
emp_details("bhanu","software_developer",45000)'''

'''def emp_details(name,designation,salary):
    name="bhanu"
    designation="software_developer"
    salary=45000
    print(name,designation,salary)
emp_details(name="name",designation="designation",salary="salary")'''


#default arguments
'''def grocery(item,price):
    print("item is %s" %item)#in the place of %s. item will print
    print("price is %.2f"  %price)#hear the price print with 2 decimal numbers
grocery("rice",2000)'''

'''def grocery(item="sugar",price=5000):  #we gave default values
    print("item is %s" %item)
    print("price is %.2f"  %price)
grocery()'''

'''def grocery(item,price=5000):  #hear we given default argument, it has been called in calling func
    print("item is %s" %item)
    print("price is %.2f"  %price)
grocery("dhal")'''


'''def grocery(item="ghee",price):  #(non default argument follows default argument).                                                                                                                                                                   
    print("item is %s" %item)       #means, hear we given non default argument item at first and then default arugument thats why it shows error.
    print("price is %.2f"  %price) #the rule. both should be default or first argument only default
grocery()'''


'''def bakery(cake,price,quantity):
    print("cake is %s" %cake)
    print("price is %.2f" %price)
    print("quantity is", quantity)

bakery("choculate cake",3000,2)'''

'''n=int(input("enter a number:"))
for i in range(1,11):
    print(n, "x", i, "=", n*i)'''


'''for i in[3,5]:
    for j in range(1,11):
        print(f"{i} x {j} = {i*j}")
    print()'''


#* arguments -->* is used to unpack the elements

'''a=[1,2,3,4,5]
print(a)
print(*a)'''#unpacking means without brackets

'''a=(1,2,3,4,5)
print(a)
print(*a)'''

'''a={1,2,3,4,5}
print(a)
print(*a)'''


'''a={"name":"bhanu","age":23}
print(a)
print(*a)'''#hear it prints only keys.remember in dict for loop and * prints only keyss


'''a="bhanu"
print(a)
print(*a)'''


'''a="bhanu kumar"
print(a) 
print(*a)'''

'''d=[5+6j]
print(d)
print(*d)'''


'''a,b,c=1,2,3,4,5,6,7,8,9  #it raise an error

print(a)
print(b)
print(c)'''

'''a,*b,c=1,2,3,4,5,6,7,8,9 
print(a)  #1
print(*b)  #2,3,4,5,6,7,8
print(c) ''' #9

'''a,b,c="bhanu"  #raise an error
print(a)
print(b)
print(c)'''



'''*a,b,c="bhanu"  
print(*a) #bha
print(b)#n
print(c)#u'''


#variable length arguments: variable length arguments automatically stores in tuples and we use *arguments
#args
'''def check(*a):
    print(a)
    print(type(a))
check()
check(3,4,5,6,7,8)
b=[1,2,3,4,5]
check(*b)
c=(5,6,7,8)
check(*c)
d={8,9,10,11,12}
check(*d)
e={"name":"bhanu","age":23}
print(*e)
'''
'''def check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int, float):   
            d=d+i      
            print(d)
check1()
check1(1,2,3,4,5)          
check1(1,2,3,4,5.5,"bhanu")'''


'''def splitbill():
    amount=int(input("enter amount:"))
    friends=int(input("enter friends:"))
    final_bill=amount/friends
    print(final_bill)
splitbill()'''
    

'''def splitbill():
    amount=int(input("enter amount:"))
    friends=int(input("enter friends:"))
    #final_bill=amount/friends
    print(f"split bill is {amount/friends}")
splitbill() '''              


'''def splitbill():
    amount=int(input("enter amount:"))
    friends=int(input("enter friends:"))
    #final_bill=amount/friends
    print("split bill is {}".format(amount/friends))
splitbill() '''              


#kwargs(**)
'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   #generally dict prints only keys but hear we are using ** so it prints keys and values
   "status":["p","q","r"]}
details(**d)'''


'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   #generally dict prints only keys but hear we are using ** so it prints keys and values
   "status":["p","q","r"]}
details(**d)'''



'''d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   
   "status":["p","q","r"]}
for x in d.values():
    print(x)'''


'''d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   
   "status":["p","q","r"]}
for x in d.keys():
    print(x)'''

'''d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   
   "status":["p","q","r"]}
for x,y in d.items():
    print(x,y)'''


'''
def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i) #it prints only keys i tereatesthrough only keys
    for i in a:
        print(a[i])#hear it prints only values cus we write a[i] means a[first value] so it prints values
details()
d={"idnos":[10,20,30],"names":["pavan","balaji","dhanush"],   
   "status":["p","q","r"]}
details(**d)
'''
#for i in d → Iterates through dictionary keys.
#i → Stores each key.
#d[i] → Accesses the value corresponding to that key.

'''def cal(*a,**b):
    d=3
    print(a)
    print(b)
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("keys is:",i)
        print("values is:",j)
            
c=[1,2,3,4,5]
cal(*c)
d={"a":"bhanu","age":25}
cal(**d)'''

#railwat ticket
#ticket price--1000
#gender--m     ,                                           f
#      >60 -->senior citizen---flat 30%-->700               >60--senior--50%--500
#     <60--> normal citizen----no discount                    <60--normal--flat-30%-->700


'''while True:
    def booking():


        ticket=1000
        if gender=="male":
            if age>=60:
                discount=ticket-(ticket * 30/100)
            else:
                discount=0
        elif gender=="female":
            if age>=60:
                discount=ticket-(ticket * 50/100)
            else:
                discount=ticket-(ticket * 30/100)
        else:
            print("invaild credentials")

        finalprice = ticket-discount
        print("original",ticket)
        print("discount",discount)
        print("final_price",finalprice)
        
    age=int(input("enter your age:"))
    gender=input("enter gender:").lower()

    booking()'''

#global and local variables
#global variable

'''a=2
def check1():
    print("inside value is",a)
check1()
print("outside value is",a)'''


#second case of global variables
'''a=4
def check2():
    a=5
    a=a+5
    print("inside value is",a)
check2()
print("outside value is",a)'''



#third case of both global and local variables


'''a=3
b=9
def check3():
    a=6
    print("inside value is",a)
    a=7
    print("updated value is",a+5)
    b=12#local variables
    b=b+a
    print("value of b is",b)
check3()
print("a value is",a)
print("b value is",b)'''



#usage of global keyword
#when user wants to create a variable inside the func directly and carry forward the updated value even outside the func then we need to use global keyword 

'''a=10
def final():
    global a
    print("inside value is", a)
    a=15
    print("updated value",a)
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''

#2
'''a=10
def final():
    global a,b
    print("inside value is", a)
    a=15
    print("updated value",a)
    #global b
    b=20
    b=b+a
    print("value of b is",b)
final()
print("a value is",a)
print("b value is",b)'''


#generators

#no tuple comprehension in above cases if we remove those braces[] and keep parenthesis() then the outcome is genearator

#list comprehension sytax
#a=[expr for var in collection/range]
'''a=[i for i in range(16)]
print(a)
print(type(a))
'''
'''
#generators
a=(i for i in range(16))
#print(a) #error
print(*a) #unpacking
print(type(a))

print(list(a))#it converts to list
print(tuple(a))#it converts to tuple
print(set(a))#it converts to set
'''
#a generator is also a func which can be used as an iterator in [loop] by producing group of values, where we can use yield keyword
#yield vs return
#return will terminate the func where as yield can pass the func and go on with every succesive iteration
#adding two values taking runtime input. by using list comprehension
'''a,b=[int(x) for x in input("enter the values").split(",")]
print(a+b)'''

'''a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b))'''# use * to unpack
'''
a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
    while a<b:
        a=a+1
        return a #it prints only first iteration number and terminates
print(check(a,b))#dont use *  while using return keyword
'''
'''
a,b=(int(x) for x in input("enter the values").split(","))
def check(a,b):
    while a<b:
        a=a+1
    return a #it prints only last number coz outside the loop
print(check(a,b))
'''


'''#yield v/s return
def mygen():
    #return "python" #it terminates after returning python
    #return "java"
    #return "ds"
    return "python", "java", "c"
print(*mygen()) #you can use star when you have multiple values

'''
'''
def mygen():
    yield "vja"
    yield "hyd"
    yield "vzg"
print(*mygen())

#next
d= mygen()
print(next(d))
print(next(d))
print(next(d))
'''




























      
















    
