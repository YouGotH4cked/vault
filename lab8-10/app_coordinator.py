import unittest
import sys

from domain.validators import CourseValidator, StudentValidator, GradeValidator
from infrastructure.repo_courses import CourseRepository
from infrastructure.repo_students import StudentRepository
from infrastructure.repo_grades import GradeRepository
from service.service_grades import GradesService
from service.service_students import StudentService
from service.service_courses import CourseService
from ui.console import Console

def run_all_tests():
    loader = unittest.TestLoader()
    suite = loader.discover("tests")
    runner = unittest.TextTestRunner(stream=sys.stdout, verbosity=1)
    result = runner.run(suite)
    if not result.wasSuccessful():
        sys.exit(1)

if __name__ == "__main__":
    run_all_tests()

repo_students = StudentRepository()
validator_students = StudentValidator()
srv_students = StudentService(repo_students, validator_students)

repo_courses = CourseRepository()
validator_courses = CourseValidator()
srv_courses = CourseService(repo_courses, validator_courses)

repo_grades = GradeRepository()
validator_grades = GradeValidator()
srv_grades = GradesService(repo_grades, repo_students, repo_courses, validator_grades)

ui = Console(srv_students, srv_courses, srv_grades)
ui.run()