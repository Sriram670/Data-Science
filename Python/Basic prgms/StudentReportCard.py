class Student:
    def __init__(self, name, roll_no):
        self.name = name
        self.roll_no = roll_no
        self.subjects = {}  

    def add_subject(self, subject, marks):
        self.subjects[subject] = marks

    def calculate_total(self):
        return sum(self.subjects.values())

    def calculate_average(self):
        if len(self.subjects) == 0:
            return 0
        return self.calculate_total() / len(self.subjects)

    def display_marklist(self):
        print("\n----- STUDENT MARKLIST -----")
        print(f"Name     : {self.name}")
        print(f"Roll No  : {self.roll_no}\n")
        
        print("Subject-wise Marks:")
        for subject, marks in self.subjects.items():
            print(f"{subject:12} : {marks}")

        print("\nTotal Marks  :", self.calculate_total())
        print("Average Marks:", round(self.calculate_average(), 2))
        print("----------------------------")

def main():
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    student = Student(name, roll)

    n = int(input("How many subjects? "))

    for i in range(n):
        subject = input("Enter subject name: ")
        marks = int(input(f"Enter marks for {subject}: "))
        student.add_subject(subject, marks)
        i+=1
    student.display_marklist()
main()
