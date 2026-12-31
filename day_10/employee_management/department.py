'''
a department is seperate file that belongs to an employee. 
for example. Rahul is the a developer who works in the software development department. 
instead of storing department information in each string, we will just create one seperate department object and will attach to the employee. 

'''

class Department:

    def __init__(self, department_name):
        self.department_name = department_name             #such as, creating software department ---> it's name is software 

    def display_department(self,):
        print(f"Department: {self.department_name}")


''' use this for verifying the above code. 

d1 = Department("sofware")
d1.display_department()'''