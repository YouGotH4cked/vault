from domain.entities import Courses


class CourseRepository:
    def __init__(self):
        self.__courses = {}

    def add_course(self, course: Courses):
        if course.get_id() in self.__courses:
            raise ValueError(f"Course with ID {course.get_id()} already exists.")
        self.__courses[course.get_id()] = course

    def remove_course(self, course: Courses):
        if course.get_id() not in self.__courses:
            raise ValueError(f"Course with ID {course.get_id()} does not exist.")
        del self.__courses[course.get_id()]

    def update_course(self, updated_course: Courses):
        if updated_course.get_id() not in self.__courses:
            raise ValueError(f"Course with ID {updated_course.get_id()} does not exist.")
        self.__courses[updated_course.get_id()] = updated_course

    def find_course(self, course: Courses):
        if course.get_id() not in self.__courses:
            return None
        return self.__courses[course.get_id()]

    def get_all(self) -> list:
        return list(self.__courses.values())


class CourseFileRepository(CourseRepository):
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
                    course_id = int(parts[0])
                    name = parts[1]
                    professor = parts[2]
                    super().add_course(Courses(course_id, name, professor))
        except FileNotFoundError:
            open(self.__file_path, "w", encoding="utf-8").close()

    def __save_to_file(self):
        with open(self.__file_path, "w", encoding="utf-8") as file:
            for course in self.get_all():
                file.write(
                    f"{course.get_id()},{course.get_name()},{course.get_professor()}\n"
                )

    def add_course(self, course: Courses):
        super().add_course(course)
        self.__save_to_file()

    def remove_course(self, course: Courses):
        super().remove_course(course)
        self.__save_to_file()

    def update_course(self, course: Courses):
        super().update_course(course)
        self.__save_to_file()
