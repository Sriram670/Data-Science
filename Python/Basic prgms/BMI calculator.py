height=float(input("Enter the height in meters:"))
weight=float(input("Enter the weight in kilograms:"))
bmi=weight/height**2
if bmi<18.5:
    print("You are underweight!")
elif bmi>=18.5 and bmi<=24.9:
    print("Normal Weight! you are healthier.")
elif bmi>=25.0 and bmi<=29.9:
    print("Over Weight!")
else:
    print("Obese!")
