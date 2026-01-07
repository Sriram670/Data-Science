import math
n=int(input("Enter a number:"))
print("Square root of number :",math.sqrt(n))

import random
print("Choose a random number between 1 and 50:",random.randint(1,50))

import random
n=[1,3,7,4,5,9]
print("Choose a element from the list:",random.choice(n))

import datetime
today=datetime.date.today()
print("Today's date is:",today)

import datetime
datetime=datetime.datetime.now()
print("Current date and time is:",datetime.strftime("%Y-%M-%d %H:%M:%S"))

import statistics
n=[1,4,5,8,9,12,15,18]
print("Mean of numbers is:",statistics.mean(n))
print("Mode of number is:",statistics.mode(n))

import os
print("Current directory:",os.getcwd())
print("List of directories:",os.listdir())
