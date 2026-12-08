from employee import Employee, emp1


class Manager(Employee):
    mgr_count = 0
    emp_count = 0

    def __init__(self, name, salary, task, position, department):
        super().__init__(name, salary)
        self.position = position
        self.department = department
        self.task = task

        if isinstance(task, dict):
            self.tasks.update(task)
        elif isinstance(task, (list, tuple)):
            for t in task:
                self.modify_task(t)
        elif task is not None:
            self.modify_task(task)

        Manager.mgr_count += 1
        Employee.emp_count = Employee.empCount
        Manager.emp_count = Employee.emp_count

    def __del__(self):
        Manager.mgr_count -= 1
        super().__del__()
        Manager.emp_count = Employee.emp_count

    def display_employee(self):
        # X = 13 -> X % 6 == 1
        # Verifică în tabelul din Tema1.v0.3.pdf dacă pentru restul 1 se afișează position (sau salary/department)
        print("Position: ", self.position)


if __name__ == "__main__":
    X = 13
    Y = 4

    num_managers = round(Y / 5)  # round(4 / 5) = 1 manager
    num_tasks = round(Y / 6)     # round(4 / 6) = 1 task
    team_department = "62_Ciubotaru_Popa"

    Employee.emp_count = Employee.empCount
    Manager.emp_count = Employee.emp_count

    managers = []
    for i in range(num_managers):
        tasks_dict = {f"Task_{i + 1}_{j + 1}": "New" for j in range(num_tasks)}
        mgr = Manager(
            name=f"Manager_{i + 1}",
            salary=8000 + i * 500,
            task=tasks_dict,
            position="Team Lead",
            department=team_department,
        )
        managers.append(mgr)

    for mgr in managers:
        mgr.display_employee()

    emp2 = Employee("Maria", 5500)
    Employee.emp_count = Employee.empCount
    Manager.emp_count = Employee.emp_count

    employees = [emp1, emp2]
    for emp in employees:
        emp.display_employee()

    print(employees[0].emp_count)
    print(managers[0].emp_count)