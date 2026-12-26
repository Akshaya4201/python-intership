
import unittest
from student_grade_book import Student, Course


class TestStudentGradeBook(unittest.TestCase):

    def setUp(self):
        self.student = Student(1, "Akshaya")

    def test_add_marks(self):
        self.student.add_marks("Python", 90)
        self.assertEqual(self.student.marks["Python"], 90)

    def test_calculate_average(self):
        self.student.add_marks("Python", 80)
        self.student.add_marks("Java", 100)
        self.assertEqual(self.student.calculate_average(), 90)

    def test_calculate_grade_A(self):
        self.student.add_marks("Python", 95)
        self.assertEqual(self.student.calculate_grade(), "A")

    def test_calculate_grade_B(self):
        self.student.add_marks("Python", 85)
        self.assertEqual(self.student.calculate_grade(), "B")

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            self.student.add_marks("Python", 120)

    def test_add_student_to_course(self):
        course = Course("Python")
        course.add_student(self.student)
        self.assertEqual(len(course.students), 1)


if __name__ == "__main__":
    unittest.main()
