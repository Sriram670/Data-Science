#print numbers from 1 to 10
i=1
for i in range (1,11):
    print(i)
    i+=1
    
#print even numbers between 1 to 50
i=1
for i in range(1,50):
    if i%2==0:
        print(i)
    i+=1
    
#Multiplication table of a given number
n=int(input("Enter a number:"))
i=1
for i in range(1,11):
    print(i,"*",n,"=",i*n)
    i+=1

#sum of first 10 natural numbers
sum=0
i=1
for i in range(1,11):
    sum=sum+i
    i+=1
print("sum is:",sum)

#Print each character of a string in new line
str1=input("Enter a string:")
for ch in str1:
    print(ch)

#print all elements of a list
list1=[2,4,3,5,6,8,7]
for i in list1:
    print(i)

#print number 10 to 1 reverse
for i in range (10,0,-1):
    print(i)

#Squares of numbers from 1 to 10
i=1
for i in range (1,11):
    print("Square of",i,":",i*i)
    i+=1

#factorial of a number
n=int(input("Enter a number:"))
i=1
fact=1
for i in range(1,n+1,1):
    fact=fact*i
print("factorial of",n,":",fact)
