

#max(),min(),sum() built in func

'''print(max(2,3,4,5,6,7,8))
print(min(2,3,4,5,6,7))

a=2,3,4,5,6,7,8,9

print(sum(a))

#or
print(sum([2,3,4,5]))'''

#task
#marks analysis report
#no of students-->5
#student1-->89
#stu2-->97
#stu3-->20
#stu4-->10
#stu5-->67

#total no of students--5
#highest marks--.97
#lowest marks--10
#total marks--
#average--

'''
students=int(input("enter no.of students:"))
marks=[]
for i in range(1,students+1):
    mark=int(input(f"student {i} marks"))
    marks.append(mark)
print("marks analysis report..")
print("total no fo students",students)
print("highest marks:",max(marks))
print("lowest marks:",min(marks))
print("total marks",sum(marks))
print("average is",sum(marks)/students) 

'''
'''
print(dir())

print(dir("__builtins__"))
'''
'''
#from keys builtin method
a="codegnan"
print(a)
print(type(a))

print(list(a))#string will convert to list
print(tuple(a))#                      tuple
print(set(a))#                        set
#print(dict(a))#you will get error.cuz key value pair.

b=dict.fromkeys(a)#print none in the place of values
print(b)


b["d"]="python"
print(b)
'''
'''
while True:
    a=float(input("a value"))#i will accept only int and float
    b=float(input("b value"))
    print(a+b)
'''

''' 
while True:
    a=input("a value")#i will accept only str
    b=input("b value")
    print(a+b)
'''
'''
while True:
    a=eval(input("a value"))#it will accept all but it need to give in str format 'bhanu'
    b=eval(input("b value"))
    print(a+b)
'''

'''#zip() we can combine multiple collections in to single collection
a=[10,20,30]
names=["bhanu","kumar","venkata"]
print(a+names)#it prints side by side

#b=zip(a,names)#shows error you must use dastatype for builtins
#print(c)

c=list(zip(a,names))#zip prints in pairs
print(c)

d=tuple(zip(a,names))
print(d)

e=set(zip(a,names))
print(e)

f=dict(zip(a,names))
print(f)
'''

'''
#BMI
def calculate_bmi():

    weight = int(input("Enter weight in kg: "))
    height = int(input("Enter height in cm: "))   

    height = height / 100  # Convert cm to m

    bmi = weight / (height ** 2)

    print("Your BMI is:", bmi)

    if bmi < 18.5:
        print("Underweight")
    elif bmi < 24.5:
        print("Healthy weight")
    elif bmi < 30:
        print("Overweight")
    else:
        print("Obesity")



calculate_bmi()
'''



#enumerate--we can give counter to the collection
'''
names=["venkata","bhanu","kumar"]#general way
for i in range(len(names)):
    print(i,names[i])
    
names=["venkata","bhanu","kumar"]
b=list(enumerate(names))#using enumerate function
print(b)
'''
'''
names=["venkata","bhanu","kumar"]
b=list(enumerate(names,100))#you can also give the defult number where the series wants to start
print(b)
'''
'''
names=["venkata","bhanu","kumar"]
b=tuple(enumerate(names))
print(b)

names=["venkata","bhanu","kumar"]
b=set(enumerate(names))
print(b)

names=["venkata","bhanu","kumar"]
b=dict(enumerate(names))
print(b)'''

#anonymous functions(nameless functions)
#ananymous functions are nameless funtions and we use a keyword called as lambda to create ananomous functions
'''def cal(x):
    d=2*x+5
    print(d)
cal(5)'''

#syntax:a=lambda arg:expr
'''a=lambda x:2*x+5
print(a(5))'''

'''a=int(input("a value"))
b= lambda x:2*x+5
print(b(a))'''

'''
b= lambda x,y:2*x*y
print(b(5,6))
'''
'''
a=int(input("a value"))
b=int(input("b value"))
c=lambda a,b:a*b
print(c(a,b))'''
'''
a="codegnan"
b=lambda a:a.upper()
print(b(a))
'''
'''
a="hello python"
#Hello Python
b=lambda a:a.title()
print(b(a))'''

'''
fname=input("enter first name:")
lname=input("enter last name:")
fullname=lambda fname,lname: fname+" "+lname.title()
print(fullname(fname,lname))
'''
'''
fname, lname = [x for x in input("Enter names: ").split(",")]

c = lambda fname, lname: (fname + " " + lname).title()

print(c(fname, lname))#error
'''           

'''
#ASCII
#CHR(),ORD()
print(chr(65))
print(chr(23))
print(chr(90))

print(ord("a"))
print(ord("z"))'''
#print(ord(97))#error
#print(chr("a"))
'''
for i in range(65,91):
    print(chr(i),end=" ")'''
'''
name= input("enter the name:")

for i in name:
    print(i,"-",ord(i))

'''

#filter
#a=[2,4,6,7,9,14,16,56,78,99,100]
'''if a%2==0:
print(a)'''

'''for i in a:
    if i%2!=0:
        print(i)'''
'''
b=list(filter(lambda i:i%2==0,a))
print(a)'''
'''
#[],(),{} 
a=[]
print(type(a))

b=()
print(type(b))

c={}
print(type(c))

d=set()
print(type(d))
'''
'''
a=[[],(),set(),{}," ",None,2,5.6,"python",7+9j,True,False]
b=list(filter(None,a))
print(b)
'''


#map()-- each object form a collection and forms a new collection
'''
a=[2,5,6,7,8,9,56]
b=[4,5,6,7,88,77,66]
c=list(map(max,a,b))#[4, 5, 6, 7, 88, 77, 66]it compares every element with each other and prints
print(c)
'''
'''
a=[2,5,6,7,8,9,56]
b=[4,5,6,7,88,77,66]
c=list(map(min,a,b)#it prints all min values
print(c)
       '''
'''
a=[2,5,6,7,8,9,66]
b=[4,5,6,7,88,77,66,55]#it dont consider 55
c=list(map(max,a,b))
print(c)
'''
'''
a=["c","c++","ml","java","python"]
b=["html","css","js","bs","react"]
c=list(map(max, a,b))
print(c)
'''

'''
a=input("data1")#normal method
b=input("data2")
print(a+b)
'''

'''
a,b=input("data").split(",") 
print(a+b)'''

'''a,b=[x for x in input("enter the names").split(",")]#using list comprehension
print(a+b)
'''
'''
a,b=[int(x) for x in input("enter the names").split(",")]
print(a+b)
'''
'''#int
a=int(input("a value"))
b=int(input("b value"))
print(a+b)
'''
'''
a,b=int(input("value").split(","))
print(a+b)#error
'''
'''
a,b=(int(x) for x in input("enter the names").split(","))
print(a+b)
'''
'''
a,b=[int(x) for x in input("enter the names").split(",")]
print(a+b)
'''
'''
a,b=map(int,input("enter the names").split(","))
print(a+b)

a=list(map(int,input("enter the names").split(",")))
print(a)

a=tuple(map(int,input("enter the names").split(",")))
print(a)

a=set(map(int,input("enter the names").split(",")))
print(a)

'''
'''
a=input("enter the key and value")
b=dict(i.split(":") for i ina.split(","))
print(b)
'''

