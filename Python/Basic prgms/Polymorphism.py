"""class calculate:
    def add(self,*args):
        print(sum(args))

obj1=calculate()
obj1.add(20,35)"""


class Greeter:
    def greet(self,name1=0,name2=0):
        self.name1=name1
        self.name2=name2
        if self.name1==0 and self.name2==0:
            print("Hello guest!")
        elif self.name2==0:
            print(f"Hello {self.name1}")
        else:
            print(f"Hello {name1},{name2}")
                  
obj=Greeter()
obj.greet()
obj.greet('Sriram')
obj.greet('Sriram','Vishnu')
