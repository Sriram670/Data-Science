#Create a class Person with a method show_name() that prints "Name: John". Create a class Student that inherits from Person and has an additional method show_course() that prints "Course: Python".

"""class Person:
    def show_name(self,name):
        self.name=name
        print(f"Name:{self.name}")
class Student(Person):
    def show_course(self,name,course):
        super().show_name(name)
        self.course=course
        print(f"Course:{self.course}")
obj1=Student()
obj1.show_course('Sriram','python')
        
#Create a class Vehicle with a method start() that prints "Vehicle started". Create a class Car that inherits from Vehicle and adds a method drive() that prints "Car is driving"

class Vehicle:
    def start(self):
        print("Vehilce started.")
class Car(Vehicle):
    def drive(self):
        super().start()
        print("Car is driving.")
car=Car()
car.drive()

#Create a class Employee with a method show_role() that prints "Role: Employee". Create a class Manager that inherits from Employee and adds a method show_department() that prints "Department: HR".

class Employee:
    def show_role(self):
        print("Role:Employee")
class Manager(Employee):
    def show_department(self):
        super().show_role()
        print("Department:HR")
obj1=Manager()
obj1.show_department()

#Create three classes: Grandparent, Parent, and Child. Each class has one method:Grandparent: show_grandparent()Parent: show_parent()Child: show_child()
#The Parent inherits from Grandparent, and Child inherits from Parent. Create an object of Child and call all three methods.

class Grandparent:
    def show_grandparent(self):
        print("Grandfather and Grandmother")
class Parent(Grandparent):
    def show_parent(self):
        print("Father & Mother")
class Child(Parent):
    def show_child(self):
        print("Son & Daughter")
obj1=Child()
obj1.show_child()
obj1.show_parent()
obj1.show_grandparent()"""

#Create three classes:Device with method device_info() → prints "General device"Laptop inherits from Device and has method laptop_info() → prints "This is a laptop"
#GamingLaptop inherits from Laptop and has method gaming_info() → prints "High performance for gaming" Create an object of GamingLaptop and call all methods.

class Device:
    def device_info(self):
        print("General Device.")
class Laptop(Device):
    def laptop_info(self):
        print("This is a laptop.")
class GamingLaptop(Laptop):
    def gaming_info(self):
        print("High performance for gaming.")
obj1=GamingLaptop()
obj1.device_info()
obj1.laptop_info()
obj1.gaming_info()
