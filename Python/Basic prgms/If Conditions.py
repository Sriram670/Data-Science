a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
if(a>b):
    print(a,"is greatest")
elif(a==b):
    print("Both numbers are same")
else:
    print(b,"is greatest")
print("*********************************************")
a=int(input("Enter a number:"))
if(a>0):
    if(a%2==0):
        print(a,"is even")
    else:
        print(a,"is odd")
else:
    print("Invalid number!")
print("*********************************************")
a=int(input("Enter a number:"))
if(a==1):
    print("January")
elif(a==2):
    print("February")
elif(a==3):
    print("March")
elif(a==4):
    print("April")
elif(a==5):
    print("May")
elif(a==6):
    print("June")
elif(a==7):
    print("July")
elif(a==8):
    print("August")
elif(a==9):
    print("September")
elif(a==10):
    print("October")
elif(a==11):
    print("November")
elif(a==12):
    print("December")
else:
    print("Invalid!")
print("*********************************************")
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=input("Enter the operator:")
if(c=='+'):
    sum=a+b
    print("Sum:",sum)
elif(c=='-'):
    dif=a-b
    print("Difference:",dif)
elif(c=='*'):
    pro=a*b
    print("Product:",pro)
elif(c=='/'):
    quo=a/b
    print("Quotient:",quo)
else:
    print("Invalid operator!")
print("*********************************************")
username="Sriram12"
password="Sriram@12"
uname=input("Enter username:")
pword=input("Enter Password:")
if(uname==username):
    if(pword==password):
        print("Login Successful!")
    else:
        print("Invalid Password!")
else:
    print("Invalid username")











