# grader.py

class Grader:
    def __init__(self):
        self.grades = {}

    def add_grade(self, student, grade):
        if grade < 0 or grade > 100:
            return "Invalid grade"
        self.grades[student] = grade
        return "Grade added"

    def get_grade(self, student):
        return self.grades.get(student, "Student not found")

    def get_letter_grade(self, student):
        grade = self.grades.get(student)
        if grade is None:
            return "Student not found"
        if grade >= 90:
            return "A"
        elif grade >= 80:
            return "B"
        elif grade >= 70:
            return "C"
        elif grade >= 60:
            return "D"
        else:
            return "F"
