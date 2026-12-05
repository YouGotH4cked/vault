import unittest
from datetime import date

from domain.entities import Students, Courses, Grades
from domain.validators import StudentValidator, CourseValidator, GradeValidator
from infrastructure.repo_courses import CourseRepository
from infrastructure.repo_students import StudentRepository
from infrastructure.repo_grades import GradeRepository
from service.service_courses import CourseService
from service.service_students import StudentService
from service.service_grades import GradesService

# Students Tests
class StudentServiceTests(unittest.TestCase):
    def setUp(self):
        self.repository = StudentRepository()
        self.service = StudentService(self.repository, StudentValidator())

    def test_add_student(self):
        self.service.add_student(1, "Ana")

        self.assertEqual(self.service.get_all(), [Students(1, "Ana")])

    def test_add_student_rejects_invalid_data(self):
        with self.assertRaisesRegex(ValueError, "Student name cannot be empty."):
            self.service.add_student(1, "")

        self.assertEqual(self.service.get_all(), [])

    def test_remove_student(self):
        self.service.add_student(1, "Ana")

        self.service.remove_student(1)

        self.assertEqual(self.service.get_all(), [])

    def test_update_student(self):
        self.service.add_student(1, "Ana")

        self.service.update_student(1, "Maria")

        self.assertEqual(self.service.find_student(1), Students(1, "Maria"))

    def test_update_student_rejects_empty_name(self):
        self.service.add_student(1, "Ana")

        with self.assertRaisesRegex(ValueError, "Student name cannot be empty."):
            self.service.update_student(1, "")

        self.assertEqual(self.service.find_student(1), Students(1, "Ana"))

    def test_find_student_returns_none_when_missing(self):
        self.assertIsNone(self.service.find_student(99))

    def test_get_all_returns_all_students(self):
        self.service.add_student(1, "Ana")
        self.service.add_student(2, "Maria")

        self.assertEqual(
            self.service.get_all(),
            [Students(1, "Ana"), Students(2, "Maria")],
        )


# Courses Tests
class CourseServiceTests(unittest.TestCase):
    def setUp(self):
        self.repository = CourseRepository()
        self.service = CourseService(self.repository, CourseValidator())

    def test_add_course(self):
        self.service.add_course(1, "FP", "Popescu")
        self.assertEqual(self.service.get_all(), [Courses(1, "FP", "Popescu")])

    def test_add_course_rejects_invalid_data(self):
        with self.assertRaisesRegex(ValueError, "Professor name cannot be empty."):
            self.service.add_course(1, "FP", "")

        self.assertEqual(self.service.get_all(), [])

    def test_remove_course(self):
        self.service.add_course(1, "FP", "Popescu")
        self.service.remove_course(1)
        self.assertEqual(self.service.get_all(), [])

    def test_update_course(self):
        self.service.add_course(1, "FP", "Popescu")
        self.service.update_course(1, "ASC", "Ionescu")

        updated = self.service.find_course(1)
        self.assertEqual(updated, Courses(1, "ASC", "Ionescu"))
        self.assertEqual(updated.get_name(), "ASC")
        self.assertEqual(updated.get_professor(), "Ionescu")

# Grades Tests
class GradesServiceTests(unittest.TestCase):
    def setUp(self):
        self.repo_students = StudentRepository()
        self.repo_courses = CourseRepository()
        self.repo_grades = GradeRepository()

        self.repo_students.add_student(Students(1, "Ana"))
        self.repo_students.add_student(Students(2, "Maria"))
        self.repo_courses.add_course(Courses(101, "FP", "Popescu"))
        self.repo_courses.add_course(Courses(102, "ASC", "Ionescu"))

        self.service = GradesService(
            self.repo_grades,
            self.repo_students,
            self.repo_courses,
            GradeValidator(),
        )

    def test_assign_grade_successfully(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))

        grades = self.service.get_all()
        self.assertEqual(len(grades), 1)
        self.assertEqual(grades[0].get_grade(), 9.5)

    def test_assign_grade_rejects_invalid_data(self):
        with self.assertRaisesRegex(ValueError, "Grade must be between 1 and 10."):
            self.service.assign_grade(1, 101, 11, date(2026, 11, 23))

        self.assertEqual(self.service.get_all(), [])

    def test_assign_grade_rejects_missing_student_or_course(self):
        with self.assertRaisesRegex(ValueError, "Student with ID 99 does not exist."):
            self.service.assign_grade(99, 101, 9.0, date(2026, 11, 23))

        with self.assertRaisesRegex(ValueError, "Course with ID 999 does not exist."):
            self.service.assign_grade(1, 999, 9.0, date(2026, 11, 23))

    def test_assign_duplicate_grade_for_same_course_raises_error(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))

        with self.assertRaisesRegex(ValueError, "already has a grade"):
            self.service.assign_grade(1, 101, 10.0, date(2026, 11, 24))

    def test_remove_grade(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))
        self.service.remove_grade(1, 101)

        self.assertEqual(self.service.get_all(), [])

    def test_get_grades_for_student(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))
        self.service.assign_grade(1, 102, 8.0, date(2026, 11, 24))
        self.service.assign_grade(2, 101, 10.0, date(2026, 11, 23))

        ana_grades = self.service.get_grades_for_student(1)
        self.assertEqual(len(ana_grades), 2)

    def test_get_grades_for_unknown_student_raises_error(self):
        with self.assertRaisesRegex(ValueError, "Student with ID 99 does not exist."):
            self.service.get_grades_for_student(99)


# REPORTS Tests
class ReportsServiceTests(unittest.TestCase):
    def setUp(self):
        self.repo_students = StudentRepository()
        self.repo_courses = CourseRepository()
        self.repo_grades = GradeRepository()

        self.repo_students.add_student(Students(1, "Ana"))
        self.repo_students.add_student(Students(2, "Maria"))
        self.repo_courses.add_course(Courses(101, "FP", "Popescu"))
        self.repo_courses.add_course(Courses(102, "ASC", "Ionescu"))

        self.service = GradesService(
            self.repo_grades,
            self.repo_students,
            self.repo_courses,
            GradeValidator(),
        )

    def test_get_students_by_course_sorted(self):
        self.service.assign_grade(1, 101, 8.0, date(2026, 11, 23))
        self.service.assign_grade(2, 101, 9.5, date(2026, 11, 24))

        # Sortare alfabetică: Ana (1), apoi Maria (2)
        sorted_alpha = self.service.get_students_by_course_sorted(101, "a")
        self.assertEqual(len(sorted_alpha), 2)
        self.assertEqual(sorted_alpha[0][0].get_id(), 1)
        self.assertEqual(sorted_alpha[0][1], 8.0)
        self.assertEqual(sorted_alpha[1][0].get_id(), 2)
        self.assertEqual(sorted_alpha[1][1], 9.5)

        # Sortare descrescătoare după notă: Maria (9.5), apoi Ana (8.0)
        sorted_grade = self.service.get_students_by_course_sorted(101, "g")
        self.assertEqual(sorted_grade[0][0].get_id(), 2)
        self.assertEqual(sorted_grade[1][0].get_id(), 1)

    def test_top_3_courses(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))
        self.service.assign_grade(2, 101, 8.0, date(2026, 11, 24))
        self.service.assign_grade(1, 102, 10.0, date(2026, 11, 25))

        top_courses = self.service.get_top_3_courses()
        self.assertEqual(len(top_courses), 2)
        self.assertEqual(top_courses[0][0].get_id(), 101)
        self.assertEqual(top_courses[0][1], 2)

    def test_top_20_percent_students(self):
        self.service.assign_grade(1, 101, 9.5, date(2026, 11, 23))
        self.service.assign_grade(2, 101, 8.0, date(2026, 11, 24))
        self.service.assign_grade(1, 102, 10.0, date(2026, 11, 25))

        top_students = self.service.get_top_20_percent_students()
        self.assertEqual(len(top_students), 1)
        self.assertEqual(top_students[0][0].get_id(), 1)
