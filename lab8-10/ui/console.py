from service.service_courses import CourseService
from service.service_students import StudentService
from service.service_grades import GradesService
from datetime import datetime


class Console:
    def __init__(self, srv_students: StudentService, srv_courses: CourseService, srv_grades: GradesService):
        self.__srv_students = srv_students
        self.__srv_courses = srv_courses
        self.__srv_grades = srv_grades

    @staticmethod
    def print_menu():
        print("\n--------- Menu ---------")
        print("--- Student Management ---")
        print("1. Add student")
        print("2. Remove student")
        print("3. Update student")
        print("4. Search student")
        print("5. List students")
        print("--- Course Management ---")
        print("6. Add course")
        print("7. Remove course")
        print("8. Update course")
        print("9. Search course")
        print("10. List courses")
        print("--- Grades Management ---")
        print("11. Assign grade")
        print("12. Remove grade")
        print("13. List grades for student")
        print("--------- Reports --------- " )
        print("14. List all students and their grades for a course")
        print("15. Top 3 most popular courses")
        print("16. Top 20% students")
        print("---" * 10)
        print("17. Exit")

    def print_students(self, students):
        if not students:
            print("No students found.")
        for student in students:
            print(student)

    def print_courses(self, courses):
        if not courses:
            print("No courses found.")
        for course in courses:
            print(course)

    def run(self):
        while True:
            Console.print_menu()
            opt = input("Enter an option: ")
            if opt == "1":
                self.__add_student_ui()
            elif opt == "2":
                self.__remove_student_ui()
            elif opt == "3":
                self.__update_student_ui()
            elif opt == "4":
                self.__search_student_ui()
            elif opt == "5":
                self.print_students(self.__srv_students.get_all())
            elif opt == "6":
                self.__add_course_ui()
            elif opt == "7":
                self.__remove_course_ui()
            elif opt == "8":
                self.__update_course_ui()
            elif opt == "9":
                self.__search_course_ui()
            elif opt == "10":
                self.print_courses(self.__srv_courses.get_all())
            elif opt == "11":
                self.__assign_grade_ui()
            elif opt == "12":
                self.__remove_grade_ui()
            elif opt == "13":
                self.print_grades()
            elif opt == "14":
                self.__list_students_and_grades_for_course_ui()
            elif opt == "15":
                self.__top_3_courses_ui()
            elif opt == "16":
                self.__top_20_percent_students_ui()
            elif opt == "17":
                print("Exiting...")
                break

# --- STUDENTS
    def __add_student_ui(self):
        try:
            student_id = int(input("Enter student ID: "))
            name = input("Enter student name: ")
            self.__srv_students.add_student(student_id, name)
            print("Student added successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __remove_student_ui(self):
        try:
            student_id = int(input("Enter student ID to remove: "))
            self.__srv_students.remove_student(student_id)
            print("Student removed successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __update_student_ui(self):
        try:
            student_id = int(input("Enter student ID to modify: "))
            new_name = input("Enter updated student name: ")
            self.__srv_students.update_student(student_id, new_name)
            print("Student updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __search_student_ui(self):
        try:
            student_id = int(input("Enter student ID to search: "))
            student_found = self.__srv_students.find_student(student_id)
            if not student_found:
                print("Student not found.")
            else:
                print(student_found)
        except ValueError as e:
            print(f"Error: {e}")

# --- COURSES
    def __add_course_ui(self):
        try:
            course_id = int(input("Enter course ID: "))
            name = input("Enter course name: ")
            professor = input("Enter professor name: ")
            self.__srv_courses.add_course(course_id, name, professor)
            print("Course added successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __remove_course_ui(self):
        try:
            course_id = int(input("Enter course ID to remove: "))
            self.__srv_courses.remove_course(course_id)
            print("Course removed successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __update_course_ui(self):
        try:
            course_id = int(input("Enter course ID to modify: "))
            new_name = input("Enter updated course name: ")
            new_professor = input("Enter updated professor name: ")
            self.__srv_courses.update_course(course_id, new_name, new_professor)
            print("Course updated successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __search_course_ui(self):
        try:
            course_id = int(input("Enter course ID to search: "))
            course_found = self.__srv_courses.find_course(course_id)
            if not course_found:
                print("Course not found.")
            else:
                print(course_found)
        except ValueError as e:
            print(f"Error: {e}")

# -- GRADES
    def __assign_grade_ui(self):
        try:
            student_id = int(input("Enter student ID: "))
            course_id = int(input("Enter course ID: "))
            grade_value = float(input("Enter grade value: "))
            date_str = input("Enter date (DD.MM.YYYY): ")
            date0 = datetime.strptime(date_str, "%d.%m.%Y").date()
            self.__srv_grades.assign_grade(student_id, course_id, grade_value, date0)
            print("Grade assigned successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def __remove_grade_ui(self):
        try:
            student_id = int(input("Enter student ID: "))
            course_id = int(input("Enter course ID: "))
            self.__srv_grades.remove_grade(student_id, course_id)
            print("Grade removed successfully.")
        except ValueError as e:
            print(f"Error: {e}")

    def print_grades(self):
        try:
            student_id = int(input("Enter student ID: "))
            grades = self.__srv_grades.get_grades_for_student(student_id)
            if not grades:
                print("No grades found.")
            for grade in grades:
                print(grade)
        except ValueError as e:
            print(f"Error: {e}")

# -- REPORTS

    def __list_students_and_grades_for_course_ui(self):
        try:
            choice = input("List by alphabetical order (a) or by grade (g)?: ")
            course_id  = int(input("Enter course ID: "))
            report = self.__srv_grades.get_students_by_course_sorted(course_id, choice)
            if not report:
                print("No students found for this course.")

            for student, grade in report:
                print(f"Student: {student}, Grade: {grade}")
        except ValueError as e:
            print(f"Error: {e}")


    def __top_3_courses_ui(self):
        try:
            top_courses = self.__srv_grades.get_top_3_courses()
            if not top_courses:
                print("No courses found.")
            for course, count in top_courses:
                print(f"{course.get_name()} (Prof. {course.get_professor()}) - students enrolled: {count}")
        except ValueError as e:
            print(f"Error: {e}")


    def __top_20_percent_students_ui(self):
        try:
            top_students = self.__srv_grades.get_top_20_percent_students()
            if not top_students:
                print("No students found.")
            for student, average in top_students:
                print(f"{student.get_name()} - average grade: {average:.2f}")
        except ValueError as e:
            print(f"Error: {e}")
