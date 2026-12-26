'''
difference between module and package
modules----
a module is a single python file it consists python code it contains functions classes and variables examples of modules such as math.py ,random.py and mymodule .py
package-----
a package is a collection of modules it contains __init.py__ file
examples of package
numpy,pandas and django
library----
a library can consists of both modules and packages
examples of library
numpy,pandas,matplotlib
note
every python file is a module and import is a keyword
every python file is saved internally with variable name as __main__
'''
'''
def greetings(name):
    print("welcome",name)
'''
'''
a=3
b=6
print("the sum is ",a+b)
'''
'''
fname=input("first name")
lname=input("last name")
print(fname+lname)'''
'''
details={"names":["harsha","harish","hanu"],
         "marks":[70,80,90]}
'''
'''
if __name__=="__main__":
    a=[10,20,30,40,50]
    #a.append("code")
    a.extend("code")
    print(a)
    '''

def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()



































