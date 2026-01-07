#Create a Person class with name and age. Inherit it into an Employee class which also has employee_id and display_details() method to print all info.

"""class Person:
    def __init__(self,name,age):
        self.name=name
        self.age=age

class Employee(Person):
    def __init__(self,name,age,employee_id):
        super().__init__(name,age)
        self.emp_id=employee_id

    def show(self):
        print(f"Name is {self.name} and age is {self.age} and Employee id is {self.emp_id}")
        
obj1=Employee('Sriram',30,101)
obj1.show()
        
#Create a class Vehicle with method start(). Inherit it in Car, and then create another class ElectricCar which inherits from Car. Each class should print its own type when initialized

class Vehicle:
    def start(self):
        print("Vehicle started.")

class Car(Vehicle):
    def message(self):
        print("Car started.")

class Electric_Car(Car):
    def show(Self):
        print("Electric Vehicle started.")

obj1=Electric_Car()
obj1.show()
obj1.message()
obj1.start()
    
#Create two classes: SmartPhone with method call(), and Camera with method click_photo(). Now create a SmartCameraPhone class that inherits from both and can use both methods.

class SmartPhone:
    def call(self,name):
        self.name=name
        print(f"calling {name}...")
class Camera:
    def click_photo(self):
        print("Picture Captured!")
class SmartCameraPhone(SmartPhone,Camera):
    pass
obj1=SmartCameraPhone()
obj1.call('Sriram')
obj1.click_photo()"""

#Create a base class Animal with method speak(). Inherit it into Dog, Cat, and Cow, each overriding speak() to make their respective sounds

class Animal:
    def speak(self):
        print("Make a sound:")
class Dog(Animal):
    def speak(self):
        print("woof woof...")
class cat(Animal):
    def speak(self):
        print("Meow...")
class cow(Animal):
    def speak(self):
        print("Mow mow...")

dog=Dog()
cat=cat()
cow=cow()
dog.speak()
cat.speak() 
cow.speak() 

