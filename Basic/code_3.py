# Create a class student, with constructor, roll number and name
# Create object and display details

class Student:

    #constructor
    def __init__(self, roll_number, name, std, marks):
        self.roll_number = roll_number
        self.name = name
        self.std = std
        self.marks = marks

    #getter
    def get_marks(self):
        return self.marks
    # setter
    def set_marks(self, new_marks):
        if self.marks <= 0 and self.marks >= 100:
            print("Existing Marks are invalid")
        elif 0 <= new_marks and new_marks <= 100:
            self.marks = new_marks
        else:    
            print("Invalid marks!!")

    #Business Logic Implementation
    def calculate_grade(self):
        if self.marks >= 0 and self.marks <=30:
            print("Grade : D")
        elif self.marks > 30 and self.marks <= 50:
            print("Grade : C")
        elif self.marks > 50 and self.marks <= 70:
            print("Grade : B")
        elif self.marks > 70 and self.marks <= 90:
            print("Grade : A")
        elif self.marks > 90 and self.marks <= 100:
            print("Grade : A+")
        else:
            print("Invalid Marks!!")
    
student1 = Student("12","Samarth","10th", 120)

try: 
    student1.set_marks(90)

except Exception as e:
    print("Error : Invalid Marks", e)

finally:
    print("Marks Validation Completed")


print("Current Marks:", student1.get_marks())

student2 = Student("13", "Parth", "12th", 10)

try:
    student2.set_marks(80)

except Exception as e:
    print("Error : Invalid Marks", e)

finally:
    print("Marks Validation Completed")

print("Current Marks:", student2.get_marks())

student1.calculate_grade()
student2.calculate_grade()



























# print(student1.name)
# print(student1.roll_number)
# print(student1.std)
# print(student1.marks)
# print(student1.get_marks())
# student1.set_marks(90)
# print(student1.marks)

# print("-------------------------------------")
# print(student2.name)
# print(student2.roll_number)
# print(student2.std)
# print(student2.marks)
# print(student2.get_marks())

