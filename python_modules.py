
'''#math module
import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,3))
print(math.tan(45))
print(math.sin(30))
print(math.log(10))
print(math.ceil(2.8))
print(math.ceil(2.9))
print(math.floor(5.9))'''
'''
import math
#print(math.round(2.6))
#print(round(2.8))

a=5.7890
print(round(a,2))

b=6.57890
print(round(b,1))


from math import pi,sqrt,log
print(pi)
print(sqrt(2))
print(log(10))

#system module
import sys
print(sys.path)

for i in sys.path:
    print(i)

print(sys.version)


import os
#os module
print(os.path)
print(os.listdir())
print(os.getcwd())
print(os.mkdir("nov26"))
print(os.listdir())
'''
'''
import os

os.chdir(r"C:\Users\Dell\Desktop\idle python")

print(os.getcwd())
print(os.listdir())
'''
'''


#random module
#to generate random number in python,randint func is used this func is defined in random module
#random
import random
a=random.sample(range(10),5)
print(a)
'''
'''
#randint()
import random
a=random.randint(20,25)
print(a)

#choice()
import random
a=[3,4,5,6,7,8,9]
b=random.choice(a)
print(b)
'''
'''
import calendar
year=2026
month=12
print(calendar.month(year,month))
'''
'''
import calendar
year=2027
print(calendar.calendar(year))
'''
'''
import calendar
a=int(input("enter the year"))
b=int(input("enter the month"))
print(calendar.month(a,b))
'''
'''
#date & time
from datetime import date
#a=date.today()
#print(a)
print(date.today())
'''
'''
import datetime
a=datetime.datetime.now()
print(a)
'''
'''
import datetime
a=datetime.date.today()
print(a.strftime("%d-%m-%y"))
'''
'''
import time
a=time.time()
print(a)#epoch time


b=time.localtime(a)
print(b)

print(f"today date is:{b.tm_mday}-{b.tm_mon}-{b.tm_year}")

#time.struct_time(tm_year=2026, tm_mon=11, tm_mday=30, tm_hour=10, tm_min=12, tm_sec=4, tm_wday=0, tm_yday=334, tm_isdst=0)

print(f" current time is : {b.tm_hour}:{b.tm_min}:{b.tm_sec}sec")


print(f"day is {b.tm_wday}{b.tm_yday}{b.tm_isdst}")
'''
'''
import random
import time
for i in range(10):
    a=random.randint(30,70)
    print(a)
    time.sleep(2)
'''



