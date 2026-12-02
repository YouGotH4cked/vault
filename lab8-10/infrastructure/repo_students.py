from domain.entities import Students

class StudentRepository:
    def __init__(self):
        self.__students = {}

    def add_student(self, student: Students):
        if student.get_id() in self.__students:
            raise ValueError(f"Student with ID {student.get_id()} already exists.")
        self.__students[student.get_id()] = student

    def remove_student(self, student: Students):
        if student.get_id() not in self.__students:
            raise ValueError(f"Student with ID {student.get_id()} does not exist.")
        del self.__students[student.get_id()]

    def update_student(self, updated_student: Students):
        if updated_student.get_id() not in self.__students:
            raise ValueError(f"Student with ID {updated_student.get_id()} does not exist.")
        self.__students[updated_student.get_id()] = updated_student

    def find_student(self, student: Students):
        if student.get_id() not in self.__students:
            return None
        return self.__students[student.get_id()]

    def get_all(self) -> list:
        return list(self.__students.values())