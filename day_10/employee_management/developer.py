'''
Developer is also an employee but a developer have a programming language and have different type of works

'''

from employee import Employee

class  Developer(Employee):
    def __init__(self, employee_id, name, salary, department, programming_language):
        super().__init__(employee_id, name, salary, department)

        self.programming_language = programming_language

    def work(self):
        print(f" Developer is coding in {self.programming_language} ")

    def display_details(self):
        super().display_details()
        print(f"Developer is programming in : {self.programming_language}")
        