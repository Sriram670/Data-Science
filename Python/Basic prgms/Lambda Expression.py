"""add=lambda x,y:x+y
print(add(13,5))

square=lambda x:x**2
print("Square is:",square(8))

check=lambda n:"Even" if n%2==0 else "Odd"
print(check(64))
print(check(17))

students=[("Sri",85),("Hari",95),("sri",94)]
sorted_students=sorted(students,key=lambda x:x[1])
print(sorted_students)"""

numbers=[3,4,5,6,7]
doubled=map(lambda x:x*2,numbers)
print(list(doubled))

