class Employee:
    def __init__(self, name):
        self.name = name
        self.reports = []

def display_employees(employee, indent=0):
    print(" " * indent + employee.name)
    for report in employee.reports:
        display_employees(report, indent + 4)


ceo = Employee("Natan1")
manager = Employee("Natan2")
worker1 = Employee("Natan3")
worker2 = Employee("Natan4")

ceo.reports.append(manager)
manager.reports.append(worker1)
manager.reports.append(worker2)

display_employees(ceo)

# class other_employee:
#     def __init__(self, name):
#         self.name = name
#         self.reporting = []

# def display_other_employee(other_employee, indent=0):
#     print(" " * indent + other_employee.name)
#     for reporting in other_employee.reporting:
#         display_other_employee(reporting, indent + 4)

# ceo2 = other_employee("Natan_new_5")
# manager_new = other_employee("Natan_new_6")
# worker3 = other_employee("Natan_new_7")
# worker4 = other_employee("Natan_new_8")

# ceo2.reporting.append(manager_new)
# manager_new.reporting.append(worker3)
# manager_new.reporting.append(worker4)

# display_other_employee(ceo2)