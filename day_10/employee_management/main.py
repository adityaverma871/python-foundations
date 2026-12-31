'''
Employee is the parent class.
manager and developer are child classes. 
department is the seperate class that employee has.
main.py manages the whole application.

'''

from employee import Employee
from manager import Manager
from department import Department
from developer import Developer

def main():
    employees = []      #Because you want to store employees using their IDs as keys.
    while True:
        print("1. Add Employee: ")
        print("2. add Manager:")
        print("3. Add Developer: ")
        print("4. Display Employee: ")
        print("5. Increase Salary: ")
        print("6. Calculate annual salary:")
        print("7. Display all employees: ")
        print("8. Demonstrate Polymorphism:")
        print("9. Exit")

        choice = int(input("Enter the option: "))

        if choice in ["1","2","3"]:
            employee_id = input("Enter the id: ")
            if employee_id in employees:
                print(f"{employee_id} already exists. ")
                continue

            name = input("Name: ")
            try:
                salary = float(input("Salary:"))
                if salary < 0:
                    print(" salary cannot be negative. ")
                    continue
            except ValueError:
                print("Invalid Salary.")
                continue

            department_name = input("Department name: ")
            department = Department(department_name)

            if choice == 1:
                employee = Employee(
                    employee_id,
                    name,
                    salary,
                    department,
                )
            elif choice==2:

                team_size = input(" Enter the team size: ")

                employee= Manager(
                    employee_id,
                    name,
                    salary,
                    department,
                    team_size
                )    
            elif choice == "3":

                language = input("Programming language: ")

                employee = Developer(
                    employee_id,
                    name,
                    salary,
                    department,
                    language
                )
            employees[employee_id]=employee
            print("Employee created successfully. ")

        elif choice in ["4", "5", "6"]:
            employee_id = input("Enter the employee id: ")

            employee = employees.get(employee_id)

            if employee is None:
                print(" Employee not found. ")
                continue

            if choice == 4:
                employee.display_details()

            elif choice == 5:
                
                try:
                    amount = float(input("Bonus amount: "))
                    employee.increase_salary(amount)

                except ValueError:
                    print("Invalid amount.")

            elif choice == 6:
                print(
                    "Annual Salary:",
                    employee.calculate_annual_salary()
                )

            elif choice == 7:
                for employee in employees.values():
                    employee.work()      

            elif choice ==8:
                break

            else: 
                print("Invalid Choice. ") 

if __name__ == "__main__":
    main()