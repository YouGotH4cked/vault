import unittest
from datetime import date

from domain.entities import Students, Courses, Grades
from infrastructure.repo_courses import CourseRepository
from infrastructure.repo_students import StudentRepository
from infrastructure.repo_grades import GradeRepository

# Students Tests
class StudentRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.repository = StudentRepository()

    def test_repository_is_empty_when_created(self):
        self.assertEqual(self.repository.get_all(), [])

    def test_add_and_find_student(self):
        student = Students(1, "Ana")

        self.repository.add_student(student)

        self.assertIs(self.repository.find_student(Students(1, "")), student)
        self.assertEqual(self.repository.get_all(), [student])

    def test_cannot_add_two_students_with_same_id(self):
        self.repository.add_student(Students(1, "Ana"))

        with self.assertRaisesRegex(
            ValueError, "Student with ID 1 already exists."
        ):
            self.repository.add_student(Students(1, "Maria"))

    def test_find_returns_none_for_unknown_student(self):
        self.assertIsNone(self.repository.find_student(Students(99, "")))

    def test_remove_student(self):
        student = Students(1, "Ana")
        self.repository.add_student(student)

        self.repository.remove_student(student)

        self.assertIsNone(self.repository.find_student(student))
        self.assertEqual(self.repository.get_all(), [])

    def test_remove_unknown_student_raises_error(self):
        with self.assertRaisesRegex(
            ValueError, "Student with ID 1 does not exist."
        ):
            self.repository.remove_student(Students(1, "Ana"))

    def test_update_student(self):
        self.repository.add_student(Students(1, "Ana"))

        updated_student = Students(1, "Maria")
        self.repository.update_student(updated_student)

        self.assertIs(self.repository.find_student(updated_student), updated_student)
        self.assertEqual(self.repository.get_all(), [updated_student])

    def test_update_unknown_student_raises_error(self):
        with self.assertRaisesRegex(
            ValueError, "Student with ID 1 does not exist."
        ):
            self.repository.update_student(Students(1, "Ana"))


if __name__ == "__main__":
    unittest.main()

# Courses Tests
class CourseRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.repository = CourseRepository()

    def test_repository_is_empty_when_created(self):
        self.assertEqual(self.repository.get_all(), [])

    def test_add_and_find_course(self):
        course = Courses(1, "FP", "Popescu")
        self.repository.add_course(course)

        self.assertIs(self.repository.find_course(Courses(1, "", "")), course)
        self.assertEqual(self.repository.get_all(), [course])

    def test_cannot_add_two_courses_with_same_id(self):
        self.repository.add_course(Courses(1, "FP", "Popescu"))

        with self.assertRaisesRegex(ValueError, "Course with ID 1 already exists."):
            self.repository.add_course(Courses(1, "ASC", "Ionescu"))

    def test_remove_course(self):
        course = Courses(1, "FP", "Popescu")
        self.repository.add_course(course)

        self.repository.remove_course(course)

        self.assertIsNone(self.repository.find_course(course))
        self.assertEqual(self.repository.get_all(), [])

    def test_update_course(self):
        self.repository.add_course(Courses(1, "FP", "Popescu"))
        updated_course = Courses(1, "ASC", "Ionescu")

        self.repository.update_course(updated_course)

        self.assertIs(self.repository.find_course(updated_course), updated_course)

# Grades Tests
class GradeRepositoryTests(unittest.TestCase):
    def setUp(self):
        self.repository = GradeRepository()

    def test_repository_is_empty_when_created(self):
        self.assertEqual(self.repository.get_all(), [])

    def test_add_and_find_grade(self):
        grade = Grades(1, 101, 9.5, date(2026, 11, 23))
        self.repository.add_grade(grade)

        self.assertIs(self.repository.find_grade(1, 101), grade)
        self.assertEqual(self.repository.get_all(), [grade])

    def test_find_returns_none_for_unknown_grade(self):
        self.assertIsNone(self.repository.find_grade(99, 101))

    def test_cannot_add_duplicate_grade_for_same_student_and_course(self):
        self.repository.add_grade(Grades(1, 101, 9.5, date(2026, 11, 23)))

        with self.assertRaisesRegex(
                ValueError,
                "Student with ID 1 already has a grade for course with ID 101.",
        ):
            self.repository.add_grade(Grades(1, 101, 10.0, date(2026, 11, 24)))

    def test_remove_grade(self):
        grade = Grades(1, 101, 9.5, date(2026, 11, 23))
        self.repository.add_grade(grade)

        self.repository.remove_grade(1, 101)

        self.assertIsNone(self.repository.find_grade(1, 101))
        self.assertEqual(self.repository.get_all(), [])

    def test_remove_unknown_grade_raises_error(self):
        with self.assertRaisesRegex(
                ValueError,
                "Grade for student ID 1 at course ID 101 does not exist.",
        ):
            self.repository.remove_grade(1, 101)

if __name__ == "__main__":
    unittest.main()