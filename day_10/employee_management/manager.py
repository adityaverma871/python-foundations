'''
manager is an employee, but manager has some special information and behaviour. 

'''
from employee import Employee

class Manager(Employee):

    def __init__(self, employee_id, name, salary, department,team_size):
        super().__init__(employee_id, name, salary, department)
        self.team_size = team_size

    def work(self):
        print("manager is managing the team")

    def display_details(self,):
        super().display_details() 
        print(f" Manger team size : {self.team_size}") 
          