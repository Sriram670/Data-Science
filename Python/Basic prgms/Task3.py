#Fibannocci series
num=int(input("Enter the number:"))
a,b=0,1
print("Fibanocci series:",a,b,end=" ")
for i in range(2,num):
    n1=a+b
    a=b
    b=n1
    print(n1,end=" ")

#Right angle triangle star pattern
rows=int(input("Enter number of rows:"))
for i in range(1,rows+1):
    for j in range(i):
        print("*",end=" ")
    print()
    
#pyramid star pattern
rows=int(input("Enter number of rows:"))
for i in range(1,rows+1):
    for j in range(rows-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()

#factorial of a number using function
def factorial(n):
    if n<0:
        print("Factorial does not exist")
    elif n==0:
        return 1
    else:
        result=1
        for i in range(1,n+1):
            result=result*i
    print(f"The factorial of {n} is {result}")
num=int(input("Enter the number:"))
factorial(num)

#Number right angled triangle
rows = int(input("Enter the row size for the pattern:"))
for i in range(1, rows + 1):
    for j in range(1, i + 1):  
        print(j, end=" ")
    print()
