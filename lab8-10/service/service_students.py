from domain.validators import StudentValidator
from domain.entities import Students
from infrastructure.repo_students import StudentRepository

class StudentService:
    def __init__(self, repo: StudentRepository, validator: StudentValidator):
        self.__repo = repo
        self.__val = validator

    def add_student(self, student_id: int, name: str):
        new_student = Students(student_id=student_id, name=name)
        self.__val.validate(new_student)
        self.__repo.add_student(new_student)

    def remove_student(self, student_id: int):
        student_to_remove = Students(student_id = student_id, name="")
        self.__repo.remove_student(student_to_remove)

    def update_student(self, student_id: int, new_name: str):
        student_to_update = Students(student_id = student_id, name=new_name)
        self.__val.validate(student_to_update)
        self.__repo.update_student(student_to_update)

    def find_student(self, student_id: int):
        student_to_find = Students(student_id = student_id, name="")
        return self.__repo.find_student(student_to_find)

    def get_all(self):
        return self.__repo.get_all()