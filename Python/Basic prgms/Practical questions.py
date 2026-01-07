#reverse a sentence
sentence=input("Enter a String:")
print(sentence[::-1])

#Two strings are rotationally equivalent
sentence=input("Enter a String:")
rev=sentence[::-1]
if sentence==rev:
    print("Strings are equivalent")
else:
    print("Strings are not equal")
# even or odd
num=int(input("Enter a number:"))
if num%2==0:
    print("Number is even")
else:
    print("Number is odd")
#Person is eligible for vote
age=int(input("Enter age:"))
if age>=18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")
#greatest among 3 numbers
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if a>b:
    if a>c:
        print("Greatest number is:",a)
    else:
        print("Greatest number is:",c)
else:
    if b>c:
        print("Greatest number is:",b)
    else:
        print("Greatest number is:",c)

#Positive,negative or zero
num=int(input("Enter a number:"))
if num>0:
    print("Number is positive")
elif num<0:
    print("Number is negative")
else:
    print("Number is zero")

#leap year or not
year=int(input("Enter a year:"))
if year%4==0:
    print("It's a leap year")
else:
    print("Not a leap year")

#Number is divisile by both 5 & 3
num=int(input("Enter a number:"))
if num%3==0 and num%5==0:
    print("Number is divisible by 3 and 5")
else:
    print("Number is not divisible by 3 and 5")
