class Details:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def getName(self):
        return self.name

    def getAge(self):
        return self.age
    
class Employee(Details):
    def __init__(self, name, age, employee_id, department):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.department = department
    def getEmployeeDetails(self):
        print("Employee Name:", self.getName())
        print("Age:", self.getAge())
        print("Employee ID:", self.employee_id)
        print("Department:", self.department)

class Patient(Details):
    def __init__(self, name, age, patient_id, disease):
        super().__init__(name, age)
        self.patient_id = patient_id
        self.disease = disease

    def getPatientDetails(self):
        print("Patient Name:", self.getName())
        print("Age:", self.getAge())
        print("Patient ID:", self.patient_id)
        print("Disease:", self.disease)


name = input("Enter employee name: ")
age = int(input("Enter employee age: "))
employee_id = input("Enter employee ID: ")
department = input("Enter department: ")
employee = Employee(name, age, employee_id, department)

print("\nEmployee Details")
employee.getEmployeeDetails()

name = input("\nEnter patient name: ")
age = int(input("Enter patient age: "))
patient_id = input("Enter patient ID: ")
disease = input("Enter disease: ")
patient = Patient(name, age, patient_id, disease)

print("\nPatient Details")
patient.getPatientDetails()
