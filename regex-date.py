#regex(regular expression)
#regular expressions are powerfull tools (module)embedded in python which is mainly used to find a pattern with in a given string or statements or files and we mainly used it for text manipulation

'''a="codegnan is in vij"
print(a)

a="codegnan\n is\t in\n vij"
print(a)
'''
#compile(),search(),findall(),split(),sub()
#sequence characters
#\w-->it matches alphanumeric
#\W-->it matches non-alphanumeric
#\d-->it matches any digit
#\D-->it matches non-digit
#\s-->it represents white spaces
#\S-->it represents non-white spaces


#compile()  --u should always take it in string format even int also
import re

a="mat map maths code cash cap mug dog donkey money"

b=re.compile(r"m\w")#\m to ascess m letter word one \w it prints only (0-2)index means "ma" if you use \w\w it prints mat if you use \w\w\w\\wit prints four letter word "math" in the list
print(b)#it just print what inside b
'''
#search() 
c=b.search(a)
print(c)
'''
'''
d=re.search(r"m\w+",a)# insead of multiple \w you can use +symbol but it prints only one word that to first word it doesn't care about count of first word you will get error when you add more+++
print(d)


e=re.findall(r"m\w+",a)#it prints all m letters 
print(*e) #*for unpacking


x=re.split(r"m",a)
print(x)

y=re.split(r"\s",a)
print(y)

y=re.split(r"\S",a)
print(y)


#sub()
y=re.sub(r"maths","science",a)
print(y)
'''
'''
a="year 2026 month 12 date 1"
b=re.findall(r"\d",a)
print(b)#it prints all digts but it splits

b=re.findall(r"\d+",a)
print(b)#it prints in combiles
'''
#file handling
#write
'''
a=open("bhanu.txt","w")
a.write("python fullstack")
a.close()
'''
'''
a=open("bhanu.txt","w")
a.write("codegnan")
a.close()
'''
'''
#append()
a=open("bhanu.txt","a")
a.write("\tdata")
a.close()
'''
'''
a=open("bhanu.txt","w")
a.write(input("enter the data"))
a.close()
'''
'''
a=open("bhanu.txt","w")
b=input("enter the data")
a.write(b)
a.close()
'''
'''
#readlines
a=open("bhanu.txt")
#print(a.read())#it will display entire content
#print(a.readline())#it will display first line
#print(a.read(6))#it will display no.of characters
#print(a.readlines())#it will display with \n
'''

#writelines()-->it makes every object side by side
'''
a=["tarun","balaji","roshan","dhanush","harsha"]
b=open("priya.txt","w")
b.writelines("\n".join(a))
b.close()
'''
'''
a=open("python_modules.py")
print(a.read())
'''


#a=open(r"C:\Users\Dell\Desktop\idle python\python_modules.py")#using regex
#print(a.read())




'''
import datetime
a=datetime.date.today()
print(a.strftime(%d-%m-%Y))
'''



