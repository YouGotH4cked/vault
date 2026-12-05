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


    def get_students_by_course_sorted(self, course_id: int, sort_by: str) -> list:
        if self.__repo_courses.find_course(Courses(course_id, "", "")) is None:
            raise ValueError(f"Course with ID {course_id} does not exist.")

        if sort_by not in ["a", "g"]:
            raise ValueError("Invalid sort option. Use 'a' for alphabetical or 'g' for grade.")

        result = []
        for grade in self.__repo_grades.get_all():
            if grade.get_course_id() == course_id:
                student = self.__repo_students.find_student(Students(grade.get_student_id(), ""))
                if student is not None:
                    result.append((student, grade.get_grade()))

        if sort_by == "a":
            result.sort(key=lambda x: x[0].get_name())
        elif sort_by == "g":
            result.sort(key=lambda x: x[1], reverse=True)

        return result


    def get_top_3_courses(self) -> list:
        fr = {}
        for grade in self.__repo_grades.get_all():
            course_id = grade.get_course_id()
            if course_id not in fr:
                fr[course_id] = 0
            fr[course_id] += 1

        top_courses = []
        for course_id, student_count in fr.items():
            course = self.__repo_courses.find_course(Courses(course_id, "", ""))
            if course is not None:
                top_courses.append((course, student_count))

        top_courses.sort(key=lambda x: x[1], reverse=True)

        return top_courses[:3]


    def get_top_20_percent_students(self) -> list:
        top_students = []

        for student in self.__repo_students.get_all():
            grades = self.get_grades_for_student(student.get_id())

            if len(grades) > 0:
                total = 0
                for grade in grades:
                    total += grade.get_grade()
                average = total / len(grades)
                top_students.append((student, average))

        if not top_students:
            return []

        top_students.sort(key=lambda x: x[1], reverse=True)
        top_count = max(1, len(top_students) * 0.2)

        return top_students[:top_count]










