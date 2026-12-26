#conditions
#if-condition by using comparision operator
#<,>,<=,>=,!=,==

'''a=2
b=4
if a<b:
    print("true")'''

'''a=3
b=4
if a>b:
    print("false")'''

'''a=8
b=9
if a<=b:
    print("less")'''


'''a=10
b=12
if b>=a:
    print("grater")'''

'''a=10
b=20
if a!=b:
    print("not equal")'''

'''a=30
b=30
if a==b:
    print("equal")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<b:
    print("less")'''

'''a=int(input("a value"))
if a>20:
    print("grater")'''

'''a="python"
if a!="java":
    print("true")'''


#if-conditions by using logical operators
#and,or,not

'''a=10
b=15
if a<b and b>a:
    print("true")'''

'''a=20
b=30
if a<=b and b>=a:
    print("true")'''

'''a=5
b=7
if a!=b and a==b:
    print("true")'''

'''a=6
b=8
if a<b or b>a:
    print("true")'''

'''a=9
b=12
if a<=b or b>=a:
    print("true")'''

'''a=8
b=10
if a!=b or a==b:
    print("true")'''


'''a=20
b=40
if not a<b:
    print("less")'''


'''a=20
b=40
if not a>b:
    print("less")'''

'''a=20
b=40
if not a<b and b>a:
    print("less")'''

'''a=30
b=40
if not a>b or b<a:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a<=b and b>=a:
    print("true")'''


'''a=int(input("a value"))
b=int(input("b value"))
if a<b or b>a:
    print("true")'''

#if-conditions by using identify operators
#is ,is not
'''a=9
if type(a) is int:
    print("it is int")'''


'''a=10
if type(a) is not int:
    print("it is int")'''

'''a=int(input("a value"))
if type(a) is int:
    print("it is int")'''

'''a=5.6
if type(a) is float:
    print("it is float")'''


'''a=float(input("a valu"))
if type(a) is float:
    print("it is float")'''
    
'''a="python"
if type(a) is str:
    print("it is str")'''


#if-condition by using membership operators
#in, not in
'''a=2,3,4,5,6,7,8,9
if 6 in a:
    print("true")'''

'''a=2,3,4,5,6,7,8
if 10 not in a:
    print("true")'''

'''a=int(input("a value"))
if 20 in a:
    print("true")'''#error

'''a=[4,5,6,7,8,9,10]
b=int(input("a value"))
if b in a:
    print("true")'''

'''a=10,20,30,40,50
b=int(input("a vaue"))
if b not in a:
    print("true")'''

#if-else conditions by using comparision operator
#>,<,>=,<=,==,!=
'''a=2
b=4
if a<b:
    print("true")
else:
    print("false")'''

'''a=2
b=4
if a>b:
     print("true")
else:
     print("false")'''

'''a=4
b=6
if a>=b:
    print("true")
else:
    print("false")'''

'''a=5
b=7
if a<=b:
    print("true")
else:
    print("false")'''

'''a=int(input("a value:"))
b=int(input("b value:"))
if a==b:
    print("true")
else:
    print("false")'''

'''a=int(input("a value:"))
b=int(input("b value:"))
if a!=b:
    print("true")
else:
    print("false")'''

#if else-conditions by using logical operators
#and,or,not
'''a=12
b=13
if a>b and b<a:
    print("true")
else:
    print("false")'''


'''a=15
b=20
if a>=b and b<=a:
    print("true")
else:
    print("false")'''


'''a=int(input("a value"))
b=int(input("b value"))
if a!=b and b==a:
    print("true")
else:
    print("false")'''

'''a=7
b=5
if a>b or b<a:
    print("true")
else:
    print("false")'''

'''a=30
b=20
if a>=b or b<=a:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
b=int(input("b value"))
if a!=b or b==a:
    print("true")
else:
    print("false")'''

'''a=20
b=40
if not a<b:
    print("less")
else:
    print("grater")'''

'''a=int(input("a value"))
b=int(input("b value"))
if  not a<=b and b>=a:
    print("true")
else:
    print("false")'''

#if else-conditions by using identify operators
#is ,is not

'''a=9
if type(a) is int:
    print("it is int")
else:
    print("it is not int")'''


'''a=10
if type(a) is not int:
    print("it is not int")
else:
    print("it is int")'''

'''a=int(input("a value"))
if type(a) is int:
    print("it is int")
else:
    print(it is not int")'''

'''a=5.6
if type(a) is float:
    print("it is float")
else:
    print("it is not float")'''


'''a=float(input("a valu"))
if type(a) is float:
    print("it is float")
else:
    print("it is not float")'''
    
'''a="python"
if type(a) is str:
    print("it is str")
else:
    print("it is not str")'''

#if else-condition by using membership operators
#in, not in
'''a=2,3,4,5,6,7,8,9
if 6 in a:
    print("true")
else:
    print("false")'''

'''a=2,3,4,5,6,7,8
if 10 not in a:
    print("true")
else:
    print("false")'''

'''a=int(input("a value"))
if 20 in a:
    print("true")
else:
    priny("false")'''#error

'''a=[4,5,6,7,8,9,10]
b=int(input("a value"))
if b in a:
    print("true")
else:
    print("false")'''

'''a=10,20,30,40,50
b=int(input("a vaue"))
if b not in a:
    print("true")
else:
    print("false")'''


#if elif else conditions  by using comparision operators

'''a=3
b=6
if a<b:
    print("less")
elif b>a:
    print("grater")
else:
    print("true")'''


'''a=3
b=6
if a>b:
    print("less")
elif b>a:
    print("grater")
else:
    print("true")'''


'''a=3
b=6
if a==b:
    print("equal")
elif b>a:
    print("grater")
else:
    print("true")'''


'''a=20
b=30
if a==b:
    print("equal")
elif a<b:
    print("not equal")
elif a<b:
    print("less")'''

#if elif else conditions  by using logical operators


'''a=12
b=13
if a>b and b<a:
    print("true")
elif a>=b and b<=a:
    print("true1")
else:
    print("false")'''




'''a=int(input("a value"))
b=int(input("b value"))
if a!=b or b==a:
    print("true")
elif a<b or b>a:
    print("true1")
else:
    print("false")'''


'''a=20
b=40
if not a<b:
    print("less")
elif not b>a:
    print("true")
else:
    print("grater")'''

#if  elif else-conditions by using identify operators
#is ,is not

'''a=9
if type(a) is int:
    print("it is int")
elif type(a) is not int:
    print("not int")
else:
    print("it is not integer")'''

#if  elif else-condition by using membership operators
#in, not in
'''a=2,3,4,5,6,7,8,9
if 6 in a:
    print("true")
elif 10 not in a:
    print("true1")
else:
    print("false")'''

#multiple if with comparision operator

'''a=5
b=10
if a<b:
    print("less")
if b>a:
    print("grater")
if a!=b:
    print("not equal")'''


'''a=5
b=10
if a==b:
    print("less")
if b>a:
    print("grater")
if a!=b:
    print("not equal")'''

#multiple if with logical operator

'''a=12
b=13
if a>b and b<a:
    print("true")
if a<=b or b>=a:
    print("true1")
if a==b or a!=b:
    print("false")'''

#multiple if with identify operator

'''a=9
if type(a) is int:
    print("it is int")
if type(a) is not int:
    print("not int")'''

#multiple if with membership operator

'''a=10,20,30,40,50
b=int(input("a vaue"))
if b not in a:
    print("false")
if b in a:
    print("true")'''


#nested if with comparision operator

'''a=3
b=7
if a<b:
    print("less")
    if b>a:
        print("grater")'''


'''a=3
b=7
if a==b:
    print("equal")
    if b>a:
        print("grater")'''


'''a=5
b=10
if a!=b:
    print("not equal")
    if a==b:
        print("equal")'''

'''a=4
b=8
if a<b:
    print("less")
    if a>b:
        print("grater")
    else:
        print("true")'''

'''a=4
b=8
if a==b:
    print("less")
    if a>b:
        print("grater")
    else:
        print("true")
else:
    print("false")'''

'''a=4
b=8
if a<b:
    print("less")
    if a>b:
        print("false")
    elif b>a:
        print("grater")
    else:
        print("true")'''

#loops()
#for(),while(),range(),break(),continue(),pass()

'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

'''a=[10,20,30,40,50]
print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''b=(5,6,7,8,9)
for i in b:
    print(i)
print(type(b))
print(type(i))'''


'''c={5,6,7,8,9}
for i in c:
    print(i)
print(type(c))
print(type(i))'''


'''a={"name":"anjali","year":2026,"month":11}
for i in a:
    print(i)
for i in a.key():
    print(i)
    print(type(a))
    print(type(i))
for i in a.values:
    print(i)
    print(type(a))
    print(type(i))
for i in a.items:
    print(i)
    print(type(a))
    print(type(i))'''


'''a=[2.3,4.5,6.7]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=["anjali","hema","pandu"]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=[2+5j,8+3j,6j]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a=[True,False]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


#loops()
#for(),while(),range(),break(),continue(),pass()

'''a=[10,20,30,40,50]
for i in a:
    print(i)'''

'''a=[10,20,30,40,50]
print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(a)'''

'''a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")'''

'''a=[10,20,30,40,50]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''b=(5,6,7,8,9)
for i in b:
    print(i)
print(type(b))
print(type(i))'''


'''c={5,6,7,8,9}
for i in c:
    print(i)
print(type(c))
print(type(i))'''


'''a={"name":"anjali","year":2026,"month":11}
for i in a:
    print(i)
for i in a.key():
    print(i)
    print(type(a))
    print(type(i))
for i in a.values:
    print(i)
    print(type(a))
    print(type(i))
for i in a.items:
    print(i)
    print(type(a))
    print(type(i))'''


'''a=[2.3,4.5,6.7]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=["anjali","hema","pandu"]
for i in a:
    print(i)
print(type(a))
print(type(i))'''


'''a=[2+5j,8+3j,6j]
for i in a:
    print(i)
print(type(a))
print(type(i))'''

'''a=[True,False]
for i in a:
    print(i)
print(type(a))
 print(type(i))'''

'''a=[2,4.5,"anju",2+5j,True]
for i in a:
    print(i)
    print(type(a))
    print(type(i))'''

'''a=[2,4.5,"anju",2+5j,True]
for i in a:
    print(i)
    print(type(i))'''

#while loop()
'''a=10
while a>1:
    print(a)'''

'''a=10
while a>1:
    print(a)
    a=a-1'''

'''a=10
while a>=1:
    print(a)
    a=a-1'''

'''a=10
while a>1:
    a=a-1
    print(a)'''

'''a=20
while a>5:
    print(a)
    a+=1'''

'''a=20
while a>=5:
    print(a)
    a-=1'''

'''a=5
while a<100:
    print(a)
    a*=2'''

#range:
'''Def of range:the range function returns a sequence of numbers,
starting from 0 by default and increments by one by
one and stops before a specified number'''

'''for i in range(10):
    print(i,end=" ")'''

'''for i in range(2,15):
    print(i)'''
'''for i in range(2,21,2):
    
    print(i)'''
