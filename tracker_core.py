# tracker_core.py
from typing import Dict, Optional, List

class Student:
    def __init__(self, name: str, roll_number: str):
        self.name = name
        self.roll_number = roll_number
        self.grades: Dict[str, float] = {}  # subject -> grade

    def add_grade(self, subject: str, grade: float):
        if not (0 <= grade <= 100):
            raise ValueError("Grade must be between 0 and 100")
        self.grades[subject] = grade

    def average(self) -> Optional[float]:
        if not self.grades:
            return None
        return sum(self.grades.values()) / len(self.grades)

    def info(self) -> dict:
        return {
            "name": self.name,
            "roll_number": self.roll_number,
            "grades": dict(self.grades),
            "average": self.average()
        }

class StudentTracker:
    def __init__(self):
        self.students: Dict[str, Student] = {}  # roll_number -> Student

    def add_student(self, name: str, roll_number: str) -> bool:
        if roll_number in self.students:
            return False
        self.students[roll_number] = Student(name, roll_number)
        return True

    def get_student(self, roll_number: str) -> Optional[Student]:
        return self.students.get(roll_number)

    def add_grade(self, roll_number: str, subject: str, grade: float) -> bool:
        s = self.get_student(roll_number)
        if s is None:
            return False
        s.add_grade(subject, grade)
        return True

    def calculate_average(self, roll_number: str) -> Optional[float]:
        s = self.get_student(roll_number)
        if s is None:
            return None
        return s.average()

    def subject_topper(self, subject: str) -> Optional[Student]:
        best = None
        best_score = -1
        for s in self.students.values():
            if subject in s.grades:
                score = s.grades[subject]
                if score > best_score:
                    best_score = score
                    best = s
        return best

    def class_average_for_subject(self, subject: str) -> Optional[float]:
        scores = [s.grades[subject] for s in self.students.values() if subject in s.grades]
        if not scores:
            return None
        return sum(scores) / len(scores)
