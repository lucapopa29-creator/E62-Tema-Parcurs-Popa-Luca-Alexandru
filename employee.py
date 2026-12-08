class Employee:
    """Common base class for all employees"""
    empCount = 0
    emp_count = 0  # adăugat minim pentru compatibilitate cu cerința emp_count

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.tasks = {}
        Employee.empCount += 1
        Employee.emp_count = Employee.empCount

    def display_emp_count(self):
        """Displays the number of employees"""
        print(f"Total employee {Employee.emp_count}")

    def display_employee(self):
        """Displays employee details"""
        print("Name : ", self.name, ", Salary: ", self.salary)

    def __del__(self):
        Employee.empCount = max(0, Employee.empCount - 1)
        Employee.emp_count = Employee.empCount

    def modify_task(self, task_name, status="New"):
        """Modifies or adds a task"""
        self.tasks[task_name] = status

    def display_task(self, status):
        """Displays tasks with a specific status"""
        print(f"Taskuri cu statusul {status}")
        for name in self.tasks.keys():
            if self.tasks[name] == status:
                print(name)


emp1 = Employee("Alin", 5000)