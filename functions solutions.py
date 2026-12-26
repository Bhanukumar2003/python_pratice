 '''1)Define a function that can accept two strings as input and print the string with maximum length in the console. If two strings have the same length, then the function should print all strings line by line.'''
 def string(s1,s2):
   if len(s1)>len(s2):
     print(s1)
   elif len(s2)>len(s1):
     print(s2)
   else:
     print(s1)
     print(s2)
 s1=input("enter string1")
 s2=input("enter string2")
 string(s1,s2)
SyntaxError: multiple statements found while compiling a single statement
 
 '''2)Define a function which can print a dictionary where the keys are numbers between 1 and 15 (both included) and the values are squares of keys'''
 
 def dict():
   d={}
   for i in range(1,16):
     d[i]=i**2
   print(d)
 dict()

'''3)Define a function which can generate a list where the values are squares of numbers between 1 and 15 (both included). Then the function needs to print the first 5 and last 5 elements in the list.'''

def lis():
  l=[]
  for i in range(1,16):
      i=i**2
      l.append(i)
  print(l)
  print("first five",l[:5]) 
  print("last five",l[10:]) 
lis()


'''5)Write a Function to generate all sentences where the subject is in ["I", "You"] and the verb is in ["Play", "Love"] and the sport is in ["Hockey", "Cricket"].'''

def sentence():
  lis=[]
  sub=["I","you"]
  ver=["play","love"]
  sport=["hockey","cricket"]
  for i in sub:
    for j in ver:
      for k in sport:
        lis=i+" "+j+" "+k
        print(lis)
sentence()

'''6)With a given list [12,24,35,24,88,120,155,88,120,155], write a Function to print this list after removing all duplicate values with original order reserved.''' 


def fun():
  list = [12,24,35,24,88,120,155,88,120,155]
  list2=[]
  for i in list:
    if i not in list2:
      list2.append(i)
  print(list2)
fun()


'''7)Write a Function that accepts a string from the user and gives the output of vowels in a given string as list along with the length of the list?'''
def fun():
  s=input("enter a string:")
  vowels=[]
  for i in s:
    if i in "aeiouAEIOU":
      vowels.append(i)
  print(vowels)
  print(len(vowels))
fun()
