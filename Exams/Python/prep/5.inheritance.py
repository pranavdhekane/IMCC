class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)

class Manager(Employee):
    def __init__(self, name, salary, dept):
        super().__init__(name, salary)
        self.dept = dept

    def display(self):
        super().display()
        print(self.dept)


M = Manager("pranav", 1212321, "physics")
E = Employee("Panda", 12341)
M.display()
E.display()
print(Employee.mro()) # method resolution order
print(Manager.mro())