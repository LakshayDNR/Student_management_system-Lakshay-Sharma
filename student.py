class Student:
    total_students = 0
    def __init__(self, roll_no, name, marks):
        self.roll_no = roll_no
        self.name = name
        self.marks = marks
        Student.total_students += 1


    def get_grade(self):
        if self.marks>=90:
            return "A"
        elif self.marks>=80:
            return "B"
        elif self.marks>=70:
            return "C"
        elif self.marks>=60:
            return "D"
        else:
            return "F"
    
    def display(self):
        print("-" * 33)
        print(f"Roll No : {self.roll_no}")
        print(f"Name    : {self.name}")
        print(f"Marks   : {self.marks}")
        print(f"Grade   : {self.get_grade()}")
        print("-" * 33)
    
    def update_marks(self,marks):
        self.marks = marks
        
    @classmethod
    def get_total_students(cls):
        return cls.total_students

    @staticmethod
    def validate_marks(marks):
        return 0 <= marks <= 100
        
    