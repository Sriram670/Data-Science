"""try:
    age=int(input("Enter your age:"))
except ValueError:
    print("Invalid value! Please enter a number.")
else:
    print("Your age is:",age)
finally:
    print("Thank you for using age checker.")"""

#pin check
try:
    pin=5677
    a=int(input("Enter the pin:"))
    if a==pin:
        print("Welcome Sriram!")
    else:
        print("Invalid pin!")
except ValueError:
    print("Invalid input!Please enter number")
finally:
    print("Thank you!")

