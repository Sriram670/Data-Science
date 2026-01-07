"""class Vehicle:
    def __init__(self,brand,name,year):
        self.brand=brand
        self.name=name
        self.year=year

    def show(self):
        print(f"I have a {self.brand} car named {self.name} of {self.year} model")

obj=Vehicle('Toyota','Urban Cruiser',2022)
obj.show()"""


# find area and perimeter of a rectangle using class

class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        area=self.length*self.width
        print(f"Area of rectangle is {area}")

    def perimeter(self):
        perimeter=2*(self.length + self.width)
        print(f"Perimeter of rectangle is {perimeter}")

obj1=Rectangle(6,4)
obj1.area()
obj1.perimeter()
