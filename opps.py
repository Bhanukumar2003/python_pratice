  #opps
# a class contains attributes or variables and methods or func that can manipulate the data
#an object is an intiation of a class
#a class is the blueprint of an object
#methods are func and defined inside the body of the class

#for pillars of oopps
'''
1.polymorphism
in polymorphism we have four types
1.operator overloading
2.operator overriding
3.method overloading
4.method overriding

2.inheritance
in inhertance we have five types
1.single inhertance
2.multiple
3.multilevel
4.hybrid
5.hierarchical

3.super function

4.encapsulation
in encapsulation we have 3 types
1.public data
2.protected(__protected)
3.private(__private)

5.abstractioin
we have 2 types
1.abstract class
2.abstract method
'''
#opps syntax
'''
class classname():
    #attributes
    name="codegnan"
    year=2018
    def fname(method_name):
        print("statements.....")
a=classname()
print(dir(a))
a.fname()
'''
'''
#class declaration
class details():
    name="pooja"
    age=28
    place="vij"
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()
'''
'''
#object instantiation
class details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.data("rajesh",22,"vij")
a.display()
a.data("suresh",23,"vij")   #we can assign new data to same object
a.display()
b=details()   #we can call by giving new object
b.data("kowshik",22,"vja")
b.display()
'''
'''
#constructor
class details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=details("bhanu",22,"hyd")
print(dir(a))
a.display()
'''
'''
class details():
    #creating a constructor
    def __init__(self):
        self.name=input("enter a name:")
        self.age=int(input("etner age:"))
        self.place=input("enter place:")
    def display(self):
        print(self.name,self.age,self.place)
a=details()
print(dir(a))
a.display()
'''

#diff b/w _ and __ when user wants to create a variable with double leading underscore our python interpreter treates it as a special viariable to avoid name conflicts
#with methods and innner classes
'''
class employee1():
    def __init__(self):
        self.name="pooja"
        self._mailid="bhanu@codegnan.com"
        self.__salary=1000000#private variable


class employee2():
    def __init__(self):
        self.name="bhanu"
        self._mailid="bhanu2@codegnan.com"
        self.__salary=1000000#private variable

class employee3():
    def __init__(self):
        self.name="bhanu"
        self._mailid="bhanu3@codegnan.com"
        self.__salary=1000000#private variable
        
a=employee1()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)
print(a._employee1__salary)

b=employee2()
print(dir(a))
print(b.name)
print(b._mailid)
#print(b.__salary)
print(b._employee2__salary)



c=employee3()
print(dir(a))
print(c.name)
print(c._mailid)
#print(c.__salary)
print(c_employee3__salary)
'''

#polymorphism

#operator overloading
'''
a=3
b=6
print(a+b)
print(a.__add__(b))
print(a.__add__(10))
print(a.__sub__(1))
print(a.__mul__(6))
#print(a.__div__(10))#error
print(a.__pow__(2))
print(a.__ge__(1))#greater than
print(a.__le__(5))#less than
print(a.__eq__(9))
a=[1,2,3,4,5,6];b=[5,6,7,8,9]#use ; to write two lists in one line
print(a.__add__(b))
print(a.__getitem__(4)) #index
print(b.__getitem__(4))
a="code";b="gnan"
print(a+b)
print(a.__add__(b))
a="python";b="course"
print(a.__add__(" "+b))#to add space
a="pooja";b="ch"
print(a.__add__(" "+b).title())
print("hello".__add__(" "+"python"))

'''
'''
#operator overriding
class A():
     def __init__(self,a):
        self.a=a
     def __add__(self,value):
         return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(5) #when you call class operator overloading prints a*b
y=B(4)
#x=5 # hear it prints a+b
#y=4
print(x+y)

'''
'''
class A:
    def __init__(self, a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a

obj1 = A(10)
obj2 = A(20)

print(obj1 + obj2)
'''

#method overloading
'''
class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends.")
x=new()
x.sum()
x.sum(3,4)
x.sum(4,5,6)
'''
'''
class new():
    def sum(self,a=3,b=4,c=5):
        if a!=4 and b!=3 and c!=4:
            print("the sum is ",a+b+c)
        elif a!=4 and b!=3:
            print("The product is",a*b)
        else:
            print("the program ends")
x=new()
x.sum()
x.sum(2,3)
x.sum(3,4,5)

'''
'''
#method overriding
class Animal():
    def speak(self):
        print("animal can make sounds")
class Dog():
    def speak(self):
        print("dog can barks")
a=Animal()
b=Dog()
a.speak()
b.speak()
'''    

'''
class car():
    def vehicle(self):
        print("car goes")
class car2():
    def vehicle(self):
        print("car goes fast")
a=car()
b=car2()
a.vehicle()
b.vehicle()
'''
'''
#inheritance
#single inheritance
class rbi():
    cash=100000
    def available_cash(cls):
        print("available cash is",cls.cash)
        print("available cash is",rbi.cash)
class hdfc(rbi):
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+rbi.cash)
a=hdfc()
a.available_cash()
a.new_cash()
'''
'''
#without inheritance
class father():
    def height(cls):
        print("height is 5.5 inches")
class mother():
    def weight(cls):
        print("weight is 55 inches")'''
        
'''
class father():
    height=55
    def faa_height(hgh):
        print("faa height:",hgh.height)
class mother():
    height=60
    def maa_weight(wgh):
        print("maa height:",wgh.height)
class child(father,mother):
    dob="16-6-2003"
    def child_details(chiild):
        print("child height:",father.height)
        print("child weight:",mother.height)
        print("child dob:",child.dob)
a=child()
a.child_details()
'''
'''
#multi-level inhertance

class grand_parent():
    def land(cls):
        print("thata land 50 acres in amaravati")
class father(grand_parent):
    def house(cls):
        print("a big house")
class nenu(father):
    def car(cls):
        print("rr car")

a=nenu()
a.land()
a.house()
a.car()
'''       
'''
#hierarchical inheritance
class employee():
    def company(self):
        print("codegnan it solutions")
class trainer(employee):
    def teaching(self):
        print("trainer teach the code")
class developer(employee):
    def develop(self):
        print("developer developes the code")
a=trainer()
b=developer()
a.company()
a.teaching()
b.company()
b.develop()
'''
'''
#hybrid inheritance
class person():
    def details(self):
        print("person is kali")
class trainer(person):
    def teaching(self):
        print("trainee teaching")
class student(person):
    def study(self):
        print("student is studying")
class program_manager(trainer,student):
    def manage(self):
        print("manager manages")
a=program_manager()
a.details()
a.teaching()
a.study()
a.manage()
'''
'''
#super()
class parent():#super class
    def __init__(self,name):
        self.name=name
        print("print constructor")
class child(parent):#sub class
    def __init__(self,name,age):
        super().__init__(name) #using super method to use the parent variables
        #self.name=name
        self.age=age
        print("child constructor")
a=child("bhanu",23)
print(a.name)
print(a.age)
'''   
#encapsulatioin
#combine multiple units in to single unit is known it as a encapsulation
'''
class A():
    publicdata=100
    def method1(self):
        print(self.publicdata)
class B(A):
    def method2(self):
        print(self.publicdata)
obj=B()
obj.method1()
obj.method2()
'''
'''
class A():
    _protecteddata=100
    def method1(self):
        print(self._protecteddata)
class B(A):
    def method2(self):
        print(self._protecteddata)
obj=B()
obj.method1()
obj.method2()
print(obj._protecteddata)
'''
'''

class A():
    __privateddata=100
    def method1(self):
        print(self.__privateddata)
class B(A):
    def method2(self):
        print(self._A__privateddata)
obj=B()
obj.method1()
obj.method2()
'''
#print(_obj.__privateddata)

#abstraction
#hiding unnecessary information from user is called abstraction in abstraction we have 2 types abstract class and abstract method
#abstract class
#one or more abstract abstract methods are called abstract class
#abstract method
#a method is declered without implementation is called abstract method
'''
class A():
    def method1(self):
        pass
obj=A()
abj.method1()
'''
'''
from abc import ABC,abstractmethod
class A():
    def method1(self):
        print("python course")
obj=A()
abj.method1()
'''
'''
from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("python course")
abj=A()
abj.method1()
'''
'''
from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("python course") 
    @abstractmethod
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("mysql")
    def method3(self):
        print("flask")
obj=B()
obj.method1()
obj.method2()
obj.method3()
'''
#pass by value and pass by reference
#pass by value
#a copy of the value is passed to the func changes made inside the func do not effect the original variable
'''
def data(x):
    x=10
    print("inside value is",x)
x=100
data(x)
print("outside value is",x)
'''
#pass by reference
#the func receives a reference to the same object changes made to a mutable object can effect the orginal object
'''
def check(a):
    a=50
    print("inside value is",a)
b=[10,20,30]
check(b)
print("outside value is",b)
'''

























































































