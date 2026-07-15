class Student:

    total_students = 0

    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def get_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"

    def display(self):
        print("-" * 35)
        print("Roll No :", self.roll_no)
        print("Name    :", self.name)
        print("Marks   :", self.marks)
        print("Grade   :", self.get_grade())
        print("-" * 35)

    @classmethod
    def get_total_students(cls):
        return cls.total_students

    @staticmethod
    def valid_marks(marks):
        return 0 <= marks <= 100
    
