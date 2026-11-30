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
    #setter
    def set_marks(self, new_marks):
        if self.marks <= 0 & self.marks >= 100:
            self.marks = new_marks
        else:    
            print("Invalid marks!!")
    
student1 = Student("12","Samarth","10th", 100)
student2 = Student("13", "Parth", "12th", 10)

print(student1.name)
print(student1.roll_number)
print(student1.std)
print(student1.marks)
print(student1.get_marks())
print("-------------------------------------")
print(student2.name)
print(student2.roll_number)
print(student2.std)
print(student2.marks)
print(student2.get_marks())

