
class Student:

    def __init__(self, name, marks):

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

        self.name = name
        self.marks = marks

    def calculate_grade(self):

        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 50:
            return "C"
        else:
            return "Needs Improvement"

    def display(self):

        print("Name:", self.name)
        print("Marks:", self.marks)
        print("Grade:", self.calculate_grade())
        print("-------------------")


# Empty list
students = []

# Number of students
n = int(input("Enter number of students: "))

for i in range(n):

    print("\nStudent", i + 1)

    name = input("Enter student name: ")

    while True:

        try:
            marks = float(input("Enter marks: "))

            student = Student(name, marks)

            students.append(student)
            break

        except ValueError as e:
            print("Invalid input:", e)
            print("Please enter marks between 0 and 100.")


# Display results
print("\n===== STUDENT RESULTS =====")

for student in students:
    student.display()
