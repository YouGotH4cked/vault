from infrastructure.repo_grades import GradeRepository
from infrastructure.repo_students import StudentRepository
from infrastructure.repo_courses import CourseRepository
from datetime import date
from domain.entities import Students, Courses, Grades
from domain.validators import GradeValidator

class GradesService:
    def __init__(self, repo_grades: GradeRepository, repo_students: StudentRepository,
                 repo_courses: CourseRepository, validator: GradeValidator):
        self.__repo_grades = repo_grades
        self.__repo_students = repo_students
        self.__repo_courses = repo_courses
        self.__val = validator

    def assign_grade(self, student_id: int, course_id: int, grade_value: float, date0: date):
        new_grade = Grades(
            student_id = student_id,
            course_id = course_id,
            grade = grade_value,
            date0 = date0
        )
        self.__val.validate(new_grade)

        if self.__repo_students.find_student(Students(student_id, name="")) is None:
            raise ValueError(f"Student with ID {student_id} does not exist.")

        if self.__repo_courses.find_course(Courses(course_id, name="", professor="")) is None:
            raise ValueError(f"Course with ID {course_id} does not exist.")

        self.__repo_grades.add_grade(new_grade)

    def remove_grade(self, student_id: int, course_id: int):
        self.__repo_grades.remove_grade(student_id, course_id)

    def get_all(self):
        return self.__repo_grades.get_all()

    def get_grades_for_student(self, student_id: int) -> list:
        if self.__repo_students.find_student(Students(student_id, "")) is None:
            raise ValueError(f"Student with ID {student_id} does not exist.")

        return [
            grade
            for grade in self.__repo_grades.get_all()
            if grade.get_student_id() == student_id
        ]