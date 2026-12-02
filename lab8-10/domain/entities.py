from datetime import date

class Students:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name

    def __str__(self):
        return f"Student ID: {self.student_id}, Name: {self.name}"

    def get_id(self):
        return self.student_id

    def get_name(self):
        return self.name

    def set_id(self, new_id):
        self.student_id = new_id

    def set_name(self, new_name):
        self.name = new_name

    def __eq__(self, other):
        if not isinstance(other, Students):
            return False
        return self.student_id == other.student_id


class Courses:
    def __init__(self, course_id, name, professor):
        self.course_id = course_id
        self.name = name
        self.professor = professor

    def __str__(self):
        return f"Course ID: {self.course_id}, Name: {self.name}, Professor: {self.professor}"

    def get_id(self):
        return self.course_id

    def get_name(self):
        return self.name

    def get_professor(self):
        return self.professor

    def set_id(self, new_id):
        self.course_id = new_id

    def set_name(self, new_name):
        self.name = new_name

    def set_professor(self, new_professor):
        self.professor = new_professor

    def __eq__(self, other):
        if not isinstance(other, Courses):
            return False
        return self.course_id == other.course_id


class Grades:
    def __init__(self, student_id, course_id, grade, date0: date):
        self.student_id = student_id
        self.course_id = course_id
        self.grade = grade
        self.date = date0

    def __str__(self):
        formatted_date = (
            self.date.strftime("%d.%m.%Y")
            if isinstance(self.date, date)
            else str(self.date)
        )
        return (
            f"Student ID: {self.student_id}, Course ID: {self.course_id}, "
            f"Grade: {self.grade}, Date: {formatted_date}"
        )

    def get_student_id(self):
        return self.student_id

    def get_course_id(self):
        return self.course_id

    def get_grade(self):
        return self.grade

    def get_date(self):
        return self.date

    def set_grade(self, new_grade):
        self.grade = new_grade

    def set_date(self, new_date):
        self.date = new_date

    def __eq__(self, other):
        if not isinstance(other, Grades):
            return False
        return (
            self.student_id == other.student_id
            and self.course_id == other.course_id
        )