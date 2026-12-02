import unittest
from datetime import date
from domain.entities import Students, Courses, Grades
from domain.validators import StudentValidator, CourseValidator, GradeValidator

# Students Tests
class StudentsTests(unittest.TestCase):
    def test_student_exposes_and_updates_its_fields(self):
        student = Students(1, "Ana")

        self.assertEqual(student.get_id(), 1)
        self.assertEqual(student.get_name(), "Ana")

        student.set_id(2)
        student.set_name("Maria")

        self.assertEqual(student.get_id(), 2)
        self.assertEqual(student.get_name(), "Maria")

    def test_students_with_same_id_are_equal(self):
        self.assertEqual(Students(1, "Ana"), Students(1, "Different name"))

    def test_students_with_different_ids_are_not_equal(self):
        self.assertNotEqual(Students(1, "Ana"), Students(2, "Ana"))
        self.assertNotEqual(Students(1, "Ana"), object())

    def test_student_has_readable_string_representation(self):
        self.assertEqual(str(Students(1, "Ana")), "Student ID: 1, Name: Ana")


class StudentValidatorTests(unittest.TestCase):
    def setUp(self):
        self.validator = StudentValidator()

    def test_valid_student_is_accepted(self):
        self.validator.validate(Students(1, "Ana"))

    def test_zero_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Student ID cannot be empty."):
            self.validator.validate(Students(0, "Ana"))

    def test_negative_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Student ID cannot be negative."):
            self.validator.validate(Students(-1, "Ana"))

    def test_empty_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Student name cannot be empty."):
            self.validator.validate(Students(1, ""))

    def test_all_invalid_fields_are_reported(self):
        with self.assertRaisesRegex(
            ValueError,
            r"Student ID cannot be empty\.\nStudent name cannot be empty\.",
        ):
            self.validator.validate(Students(0, ""))


# Courses Tests
class CoursesTests(unittest.TestCase):
    def test_course_exposes_and_updates_its_fields(self):
        course = Courses(1, "AF", "Popescu")

        self.assertEqual(course.get_id(), 1)
        self.assertEqual(course.get_name(), "AF")
        self.assertEqual(course.get_professor(), "Popescu")

        course.set_id(2)
        course.set_name("ASC")
        course.set_professor("Ionescu")

        self.assertEqual(course.get_id(), 2)
        self.assertEqual(course.get_name(), "ASC")
        self.assertEqual(course.get_professor(), "Ionescu")

    def test_courses_with_same_id_are_equal(self):
        self.assertEqual(Courses(1, "FP", "Popescu"), Courses(1, "ASC", "Ionescu"))

    def test_courses_with_different_ids_are_not_equal(self):
        self.assertNotEqual(Courses(1, "AF", "Popescu"), Courses(2, "FP", "Popescu"))
        self.assertNotEqual(Courses(1, "AF", "Popescu"), object())

    def test_course_has_readable_string_representation(self):
        self.assertEqual(
            str(Courses(1, "AF", "Popescu")),
            "Course ID: 1, Name: AF, Professor: Popescu",
        )


class CourseValidatorTests(unittest.TestCase):
    def setUp(self):
        self.validator = CourseValidator()

    def test_valid_course_is_accepted(self):
        self.validator.validate(Courses(1, "AF", "Popescu"))

    def test_zero_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Course ID cannot be empty."):
            self.validator.validate(Courses(0, "AF", "Popescu"))

    def test_negative_id_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Course ID cannot be negative."):
            self.validator.validate(Courses(-1, "AF", "Popescu"))

    def test_empty_name_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Course name cannot be empty."):
            self.validator.validate(Courses(1, "", "Popescu"))

    def test_empty_professor_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Professor name cannot be empty."):
            self.validator.validate(Courses(1, "AF", ""))

# Grades Tests
class GradesTests(unittest.TestCase):
    def test_grade_exposes_and_updates_its_fields(self):
        assigned_date = date(2026, 11, 23)
        grade = Grades(1, 101, 9.5, assigned_date)

        self.assertEqual(grade.get_student_id(), 1)
        self.assertEqual(grade.get_course_id(), 101)
        self.assertEqual(grade.get_grade(), 9.5)
        self.assertEqual(grade.get_date(), assigned_date)

        new_date = date(2026, 11, 24)
        grade.set_grade(10.0)
        grade.set_date(new_date)

        self.assertEqual(grade.get_grade(), 10.0)
        self.assertEqual(grade.get_date(), new_date)

    def test_grades_with_same_student_and_course_are_equal(self):
        g1 = Grades(1, 101, 9.5, date(2026, 11, 23))
        g2 = Grades(1, 101, 7.0, date(2026, 11, 24))

        self.assertEqual(g1, g2)

    def test_grades_with_different_student_or_course_are_not_equal(self):
        g1 = Grades(1, 101, 9.5, date(2026, 11, 23))

        self.assertNotEqual(g1, Grades(2, 101, 9.5, date(2026, 11, 23)))
        self.assertNotEqual(g1, Grades(1, 102, 9.5, date(2026, 11, 23)))
        self.assertNotEqual(g1, object())

    def test_grade_has_readable_string_representation(self):
        grade = Grades(1, 101, 9.5, date(2026, 11, 23))
        self.assertEqual(
            str(grade),
            "Student ID: 1, Course ID: 101, Grade: 9.5, Date: 23.11.2026",
        )


class GradeValidatorTests(unittest.TestCase):
    def setUp(self):
        self.validator = GradeValidator()

    def test_valid_grade_is_accepted(self):
        self.validator.validate(Grades(1, 101, 1, date(2026, 11, 23)))
        self.validator.validate(Grades(1, 101, 10, date(2026, 11, 23)))

    def test_invalid_ids_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Student ID cannot be empty."):
            self.validator.validate(Grades(0, 101, 9, date(2026, 11, 23)))

        with self.assertRaisesRegex(ValueError, "Student ID cannot be negative."):
            self.validator.validate(Grades(-1, 101, 9, date(2026, 11, 23)))

        with self.assertRaisesRegex(ValueError, "Course ID cannot be empty."):
            self.validator.validate(Grades(1, 0, 9, date(2026, 11, 23)))

        with self.assertRaisesRegex(ValueError, "Course ID cannot be negative."):
            self.validator.validate(Grades(1, -5, 9, date(2026, 11, 23)))

    def test_grade_outside_bounds_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "Grade must be between 1 and 10."):
            self.validator.validate(Grades(1, 101, 0.5, date(2026, 11, 23)))

        with self.assertRaisesRegex(ValueError, "Grade must be between 1 and 10."):
            self.validator.validate(Grades(1, 101, 10.5, date(2026, 11, 23)))

if __name__ == "__main__":
    unittest.main()