name = input("Enter the student's name: ")
class Student:
    def __init__(self, name):
        self.a = name
    def show(self):
        print("This is non-parameterized constructor")
        print(f"Welcome, {self.a}!")
student = Student(name)
student.show()
