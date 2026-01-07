#print numbers from 1 to 10 using while loop
"""i=1
while i<11:
    print(i)
    i+=1
    
#print odd numbers between 1 and 30
i=1
while i<31:
    if i%2!=0:
        print(i)
    i+=1
    
#Reverse a number
n=int(input("Enter a number:"))
rev=0
i=0
while n>0:
    i=n%10
    rev=rev*10+i
    n=n//10
print("Reversed number:",rev)

# Sum of digits of number
n=int(input("Enter a number:"))
sum=0
while n>0:
    i=n%10
    sum=sum+i
    n=n//10
print("Sum of digits:",sum)

#print digits of a number individually
n=int(input("Enter a number:"))
while n>0:
    i=n%10
    print(i)
    n=n//10

#find the largest digit in a number
num=int(input("Enter the number:"))
largest_digit=0
if num==0:
    print("Invalid input")
while num>0:
    digit=num%10
    if digit>largest_digit:
        largest_digit=digit
    num=num//10
print("Largest digit:",largest_digit)

#print a countdown from 10 to 1
i=10
while i>0:
    print(i)
    i-=1

#simple calculator until exit is typed
while True:
    print("---Simple calculator---")
    print("Enter exit to quit")
    print("Supported operations:+,-,*,/")
    operation=input("Enter Operation(+,-,*,/) or 'exit':").lower()
    if operation=='exit':
        print("Exiting calculator")
        break
    if operation not in('+','-','*','/'):
        print("Invalid operation")
        continue
    a=int(input("Enter the first number:"))
    b=int(input("Enter the second number:"))
    if operation=='+':
        result=a+b
    elif operation=='-':
        result=a-b
    elif operation=='*':
        result=a*b
    elif operation=='/':
        if b==0:
            print("Error:Division by zero not possible")
            continue
        result=a/b
    print(f"Result:{result}")"""

#Keep taking input until the user enters 0
user_input=int(input("Enter a value:"))
while user_input!=0:
    print("Entered value:",user_input)
    user_input=int(input("Enter a value:"))
print("Input is zero")
