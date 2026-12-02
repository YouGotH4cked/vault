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