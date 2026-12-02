from domain.entities import Courses
from domain.validators import CourseValidator
from infrastructure.repo_courses import CourseRepository


class CourseService:
    def __init__(self, repo: CourseRepository, validator: CourseValidator):
        self.__repo = repo
        self.__val = validator

    def add_course(self, course_id: int, name: str, professor: str):
        new_course = Courses(course_id=course_id, name=name, professor=professor)
        self.__val.validate(new_course)
        self.__repo.add_course(new_course)

    def remove_course(self, course_id: int):
        course_to_remove = Courses(course_id=course_id, name="", professor="")
        self.__repo.remove_course(course_to_remove)

    def update_course(self, course_id: int, new_name: str, new_professor: str):
        course_to_update = Courses(
            course_id=course_id, name=new_name, professor=new_professor
        )
        self.__val.validate(course_to_update)
        self.__repo.update_course(course_to_update)

    def find_course(self, course_id: int):
        course_to_find = Courses(course_id=course_id, name="", professor="")
        return self.__repo.find_course(course_to_find)

    def get_all(self):
        return self.__repo.get_all()