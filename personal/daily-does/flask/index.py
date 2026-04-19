from pydantic import BaseModel
from dataclasses import dataclass

class Registration(BaseModel):
    username: str
    email: str
    password: str


class myModule:
    def __init__(self, name, course_duration, grade):
        self.name = name
        self.course_duration = course_duration
        self.grade = grade

    def calculate_grade(self):
        if self.grade >= 90:
            return "A"
        elif self.grade >= 80:
            return "B"
        elif self.grade >= 70:
            return "C"
        elif self.grade >= 60:
            return "D"
        else:
            return "F"
        
    def is_passed(self):
        if self.grade >= 60:
            return True
        else:
            return False
        
    def is_honors(self):
        if self.grade >= 90:
            return True
        else:
            return False
        
@dataclass
class Professors:
    name: str
    department: str
    lecture_hours : int

lecture1 = Professors(name="Dr. Smith", department="Computer Science", lecture_hours=3)
print(lecture1)
        

module1 = myModule("Python", 6, 85)
module2 = myModule("Java", 4, 92)
print(module1.calculate_grade())
print(module1.is_passed())
print(module1.is_honors())

print(module2)


class mySummary(myModule):
    def __init__(self, name, course_duration, grade, summary):
        super().__init__(name, course_duration, grade)
        self.summary = summary

    def display_summary(self):
        return f"{self.name} - {self.course_duration} months - Grade: {self.grade} - Summary: {self.summary}"