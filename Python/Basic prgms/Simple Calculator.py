def calculator():
    while True:
        print("---Simple calculator---")
        print("1.Addition")
        print("2.Subtraction")
        print("3.Multiplication")
        print("4.Division")
        print("5.Exit")
        ch=int(input("Enter your choice between 1 and 5:"))
        if ch==1:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print(a+b)
        elif ch==2:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print(a-b)
        elif ch==3:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            print(a*b)
        elif ch==4:
            a=int(input("Enter first number:"))
            b=int(input("Enter second number:"))
            if b==0:
                print("Division by zero not possible")
                continue
            print(a/b)
        elif ch==5:
            break
        else:
            print("Invalid choice!")
calculator()
    
        
        
