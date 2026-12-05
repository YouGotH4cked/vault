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

class GradeFileRepository(GradeRepository):
    def __init__(self, file_path: str):
        super().__init__()
        self.__file_path = file_path
        self.__load_from_file()

    def __load_from_file(self):
        try:
            with open(self.__file_path, "r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split(",")
                    student_id = int(parts[0])
                    course_id = int(parts[1])
                    grade_value = float(parts[2])
                    date_obj = datetime.strptime(parts[3], "%d.%m.%Y").date()
                    super().add_grade(
                        Grades(student_id, course_id, grade_value, date_obj)
                    )
        except FileNotFoundError:
            open(self.__file_path, "w", encoding="utf-8").close()

    def __save_to_file(self):
        with open(self.__file_path, "w", encoding="utf-8") as file:
            for grade in self.get_all():
                date_str = grade.get_date().strftime("%d.%m.%Y")
                file.write(
                    f"{grade.get_student_id()},{grade.get_course_id()},"
                    f"{grade.get_grade()},{date_str}\n"
                )

    def add_grade(self, grade: Grades):
        super().add_grade(grade)
        self.__save_to_file()

    def remove_grade(self, student_id: int, course_id: int):
        super().remove_grade(student_id, course_id)
        self.__save_to_file()
# fisier text repository
# fisier json
