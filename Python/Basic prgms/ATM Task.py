def ATM():
    pin=5677
    name="Sriram"
    balance=4000
    print("--Welcome to ATM--")
    a=int(input("Enter your pin:"))
    if a==pin:
        print(f'Welcome,{name}!')
    else:
        print("Invalid pin!")
    while True:
        print("Choose your Operation:")
        print("1.Deposit Cash")
        print("2.Withdraw Cash")
        print("3.Check Balance")
        print("4.Exit")
        ch=int(input("Choose your operation to be performed:"))
        if ch==1:
            b=int(input("Enter the amount to be added:"))
            balance=balance+b
            print("Balance is:",balance)
        elif ch==2:
            b=int(input("Enter the amount to be withdraw:"))
            if b>balance:
                print("Insufficient balance!")
            else:
                balance=balance-b
                print("Balance is:",balance)
        elif ch==3:
            print("Balance is:",balance)
        elif ch==4:
            break
        else:
            print("Invalid Operation!")
ATM()
