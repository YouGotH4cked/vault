from domain.entities import Grades

class GradeRepository:
    def __init__(self):
        self.__grades = {}

    def add_grade(self, grade: Grades):
        key = (grade.student_id, grade.course_id)
        if key in self.__grades:
            raise ValueError(
                f"Student with ID {grade.student_id} already has a grade "
                f"for course with ID {grade.course_id}."
            )
        self.__grades[key] = grade

    def remove_grade(self, student_id: int, course_id: int):
        key = (student_id, course_id)
        if key not in self.__grades:
            raise ValueError(
                f"Grade for student ID {student_id} at course ID {course_id} "
                f"does not exist."
            )
        del self.__grades[key]

    def find_grade(self, student_id: int, course_id: int):
        return self.__grades.get((student_id, course_id), None)

    def get_all(self) -> list:
        return list(self.__grades.values())


# fisier text repository
# fisier json