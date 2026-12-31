'''
manager and developer will reuse this file and it's functionality.
'''
class Employee:
    company_name = " Anytime Work Done"

    def __init__(self, employee_id, name, salary, department):
        self.employee_id = employee_id
        self.name = name
        self.__salary = salary                     #Because you want salary changes to happen through controlled methods instead of casually modifying the attribute from outside the class.
        self.department = department

    def get_salary(self):
        return self.__salary

    def increase_salary(self,amount):
        if amount>=0:
            self.get_salary += amount
            print(" Salary updated")
        else:
            print("Invalid Bonus Amount. ")

    def calculate_annual_salary(self,):
        return self.__salary *12

    def work(self):
        print("Employee is working. ")

    def display_details(self):

        print("\n------------Employee Details--------------")
        print(f"Employee ID: {self.employee_id}")
        print(f"Company name : {self.company_name}")
        print(f"Employee name : {self.name}")
        print(f"Current salary: {self.get_salary:.2f}")
        self.department.display_deparment()
