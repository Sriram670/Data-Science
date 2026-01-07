class BankAccount:
    def Deposit(self,Account_holder,balance):
        self.name=Account_holder
        self.balance=balance
        print(f"Welcome {self.name}")
        print(f"Balance is: {self.balance}")
        deposit=int(input("Enter the amount to be deposit:"))
        if deposit==0:
            New_balance=self.balance
        else:
            New_balance=self.balance+deposit
        print("Balance is:",New_balance)
        
    def withdraw(self,balance):
        self.balance=balance
        amount=int(input("Enter the amount to be withdraw:"))
        if amount>self.balance:
            print("Insufficienct balance!")
            print("Balance is:",self.balance)
        else:
            New_balance=self.balance-amount
            print("Balance is:",New_balance)

obj1=BankAccount()
obj1.Deposit('Sriram',6000)
obj1.withdraw(6000)
