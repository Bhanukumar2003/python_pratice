#list comprehension

#syntax
#a=[expr for var in collection/range]
'''a=["hyd","vzg","vja"]
b=[i.title() for i in a]   #use captilize() to convert capital letter from first word. to capitalize all the words in a string use title()
print(b)'''


'''a=[1,2,3,4,5,6,7,8,12,13]
a=[i*i for i in a]
print(a)'''

'''a=[1,2,3,4,5,6,7,8,12,13]
a=[i**2 for i in a]  #**means square
print(a)'''


'''a=[1,2,3,4,5,6,7,8,12,13]
a=[pow(i,2) for i in a]  #pow() is a build in method power()
print(a)'''


'''a=[i for i in range(16)]
print(a)'''

'''a=[i for i in range(21) if i%2==0]
print(a)'''
#[expression for item in iterable if condition]

#Part	        Meaning
#Expression	What value you want to store
#for	        Loop through elements
#item	        Variable that takes each value
#iterable	List, tuple, range, string, etc.
#if	        Optional condition

'''a=[i*i for i in range(21) if i%2==0]
print(a)'''

'''a=["apple","mango","kiwi","grapes","dragon","berry","banana"]
s=[i for i in a if "a" in i]
print(s)'''


'''a=["apple","mango","kiwi","grapes","dragon","berry","banana"]
s=[i for i in a if "a" not in i]
print(s)'''

#no-elif usage in list comprehension
#if-else usage in list comprehension

'''a=[i*i if i%2==0 else i*5 for i in range(31)]  #[expression1 if condition else expression2 for item in iterable]
print(a)'''

'''a=[1,2,3,4,5]
b=[5,4,3,2,1]
#out = [a[i] + b[i] for i in range(5)]
out = [a[i] + b[i] for i in range(len(a))]
print(out)'''

































