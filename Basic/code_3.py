# Create a class student, with constructor, roll number and name
# Create object and display details

class Student:
    
    def __init__(self, roll_number, name, std):
        self.roll_number = roll_number
        self.name = name
        self.std = std


student1 = Student("12","Samarth","10th")
student2 = Student("13", "Parth", "12th")

print(student1.name)
print(student1.roll_number)
print(student1.std)
print("-------------------------------------")
print(student2.name)
print(student2.roll_number)
print(student2.std)

