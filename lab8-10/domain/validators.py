from domain.entities import Students, Courses, Grades
from datetime import date

class StudentValidator:
    def validate(self, student: Students):
        errors = []
        if not student.get_id():
            errors.append("Student ID cannot be empty.")
        if not student.get_name():
            errors.append("Student name cannot be empty.")
        if student.get_id() < 0:
            errors.append("Student ID cannot be negative.")

        if errors:
            raise ValueError("\n".join(errors))

class CourseValidator:
    def validate(self, course: Courses):
        errors = []
        if not course.get_id():
            errors.append("Course ID cannot be empty.")
        if not course.get_name():
            errors.append("Course name cannot be empty.")
        if not course.get_professor():
            errors.append("Professor name cannot be empty.")
        if course.get_id() < 0:
            errors.append("Course ID cannot be negative.")

        if errors:
            raise ValueError("\n".join(errors))

class GradeValidator:
    def validate(self, grade: Grades):
        errors = []
        if not grade.get_student_id():
            errors.append("Student ID cannot be empty.")
        if grade.get_student_id() < 0:
            errors.append("Student ID cannot be negative.")
        if not grade.get_course_id():
            errors.append("Course ID cannot be empty.")
        if grade.get_course_id() < 0:
            errors.append("Course ID cannot be negative.")
        if grade.get_grade() < 1 or grade.get_grade() > 10:
            errors.append("Grade must be between 1 and 10.")
        if not isinstance(grade.get_date(), date):
            errors.append("Date must be a in a valid format (DD-MM-YYYY).")

        if errors:
            raise ValueError("\n".join(errors))
