#Create a base class Animal with method speak(). Inherit it into Dog, Cat, and Cow, each overriding speak() to make their respective sounds
"""class Animal:
    def speak(self):
        print("Make a sound:")
class cow(Animal):
    def speak(self):
        print("Mow mow...")

class sheep:
    def speak(self):
        print("Baa..")

cow=cow()
sheep=sheep()
cow.speak()
sheep.speak()

#Create a base class Vehicle with a method horn(). Create two subclasses: Car and Bike. Override horn() in each to print:"Car horn: Beep Beep" "Bike horn: Peep Peep"
class Vehicle:
    def horn(self):
        print("Press horn...")
class Car(Vehicle):
    def horn(self):
        print("Beep Beep...")

class Bike(Vehicle):
    def horn(self):
        print("Peep Peep")

car=Car()
bike=Bike()
car.horn()
bike.horn()

#Create a class Shape with a method perimeter(). Create subclasses Square and Triangle and override perimeter()
class Shape:
    def perimeter(self):
        print("Perimeter..")
class Square(Shape):
    def perimeter(self,side):
        self.side=side
        self.perimeter=4*self.side
        print(f"Perimeter of square:{self.perimeter}")
class Triangle(Shape):
    def perimeter(self,side1,side2,side3):
        self.a=side1
        self.b=side2
        self.c=side3
        self.perimeter=self.a+self.b+self.c
        print(f"Perimeter of triangle:{self.perimeter}")
obj1=Square()
obj2=Triangle()
obj1.perimeter(5)
obj2.perimeter(3,4,5)"""

#Create a base class called Shape with a method area(). Then create two derived classes: Rectangle and Circle. Override the area() method in both classes to compute their respective areas.
class Shape:
    def area(self):
        print("Area..")
class Rectangle(Shape):
    def area(self,l,b):
        self.length=l
        self.breadth=b
        self.area=self.length*self.breadth
        print(f"Area of rectangle:{self.area}")
class Circle(Shape):
    def area(self,r):
        self.radius=r
        self.area=3.14*self.radius*self.radius
        print(f"Area of Circle:{self.area}")
rect=Rectangle()
cir=Circle()
rect.area(6,4)
cir.area(5)
