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


class StudentFileRepository(StudentRepository):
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
                    name = parts[1]
                    super().add_student(Students(student_id, name))
        except FileNotFoundError:
            # Dacă fișierul nu există încă la prima rulare, îl creăm gol
            open(self.__file_path, "w", encoding="utf-8").close()

    def __save_to_file(self):
        with open(self.__file_path, "w", encoding="utf-8") as file:
            for student in self.get_all():
                file.write(f"{student.get_id()},{student.get_name()}\n")

    def add_student(self, student: Students):
        super().add_student(student)
        self.__save_to_file()

    def remove_student(self, student: Students):
        super().remove_student(student)
        self.__save_to_file()

    def update_student(self, student: Students):
        super().update_student(student)
        self.__save_to_file()
