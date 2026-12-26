
import json


class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.marks = {}

    def add_marks(self, course_name, mark):
        if not 0 <= mark <= 100:
            raise ValueError("Marks must be between 0 and 100")
        self.marks[course_name] = mark

    def calculate_average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def calculate_grade(self):
        average = self.calculate_average()

        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"


class Course:
    def __init__(self, course_name):
        self.course_name = course_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)


def save_data(students, filename="students.json"):
    data = []

    for student in students:
        data.append({
            "student_id": student.student_id,
            "name": student.name,
            "marks": student.marks,
            "average": student.calculate_average(),
            "grade": student.calculate_grade()
        })

    with open(filename, "w") as file:
        json.dump(data, file, indent=4)


def load_data(filename="students.json"):
    with open(filename, "r") as file:
        data = json.load(file)

    students = []

    for item in data:
        student = Student(item["student_id"], item["name"])
        student.marks = item["marks"]
        students.append(student)

    return students
