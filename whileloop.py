'''a=10
while a>1:
    print(a)
    a=a-1'''
'''a=1
while a<30:
     print(a)
     a+=1'''

'''a=40
while a>30:
      a-=1
      print(a)'''
    
'''a=40
while a>=30:
      a-=1
      print(a)'''

'''a=2
while a<30:
      print(a)
      a*=2'''

'''while True:           #you can use 1 also. cuz 1==true
    age=int(input("enter age:"))
    if age>=18:
        print("eligible for vote")
    else:
        print("not eligible") ''' 


'''n = int(input("Enter number of students: "))

i = 0

while i in range(n):

    marks = int(input("Enter marks: "))

    if marks in range(90, 101):
        print("Grade A")

    elif marks in range(80, 90):
        print("Grade B")

    elif marks in range(70, 80):
        print("Grade C")

    elif marks in range(60, 70):
        print("Grade D")

    elif marks in range(50, 60):
        print("Grade E")

    else:
        print("Fail")

    i += 1'''

'''while True:   #this is wrong way when we use for loop grade a prints 10 times cuz it is a loop
    marks=int(input("enter the marks:"))
    for marks in range(91,101):
        print("grade a")'''


#break
'''a=20
while a>1:
    print(a)
    a=a-1
    if a==10:
        break'''

'''a=20
while a>1:
    a=a-1
    if a==10:
        break
    print(a)'''

'''a=20
while a>1:
    a=a-1
    if a==10:
        break
print(a)'''

'''for i in range(10):
    if i==6:
        break
    print(i)'''

'''for i in range(10):
    print(i)
    if i==6:
        break'''
   
'''for i in range(10):
    if i==6:
        break
print(i)'''


'''a="python" # hear it prints python name for 3 timess cuz we give h so count 3. we print (a)
for i in a:
    if i=="h":
        break
    print(a)'''


'''a="python" #hear it prints letters p,y,t coz we print (i)
for i in a:
    if i=="h":
        break
    print(i)'''

#continue

'''a=10
while a>1:
    a=a-1
    if a==5:
        continue
    print(a)  '''  #print should be last when we are using continue statement
    

'''for i in range(15):
    if i==4:
        continue
    print(i)'''

'''a ="python"
for i in a:
    if i=="t":
        continue
    print(i)'''

#pass

'''a=15
while a>1:
    print(a)
    a=a-1
    if a==6:
        pass '''  #hear we have given if condition but we did not tell any thing like what happen if a==6
#like break or continue after this.generally we get an error. but hear we use pass means no error



#ATM application


amount = 100000
cards = ["visa", "mastercard"]
password = 1234

credentials = input("Please enter the card: ")

if credentials in cards:

    print("Welcome to the bank")

    passs = int(input("Enter password: "))

    if passs == password:

        print("Correct password")

        options = {
            1: "bal_enq",
            2: "withdraw",
            3: "exit"
        }

        while True:

            print("\n1. Balance Enquiry")
            print("2. Withdraw")
            print("3. Exit")

            choice = int(input("Enter one option: "))

            if choice == 1:
                print(f"Balance: {amount}")

            elif choice == 2:

                withdraw_amount = int(input("Enter the amount: "))

                if withdraw_amount <= amount:
                    amount -= withdraw_amount
                    print("Withdrawal successful")
                    print(f"Remaining balance: {amount}")

                else:
                    print("Insufficient balance")

            elif choice == 3:
                print("Thank you for using our bank")
                break

            else:
                print("Invalid option")

    else:
        print("Incorrect password")

else:
    print("Invalid card")

        

        








