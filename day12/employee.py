#crate class employee //attributes: name, emp_id, salary //methods add_bonus, ishighe_earner, display //prints emp_id, name, salary, hoger earner status yss or no

class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary
    def add_bonus(self, bonus):
        self.salary += bonus
    def is_high_earner(self):
        return self.salary > 100000
    def display(self):        
        print(f"Employee ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print(f"Higher Earner: {'Yes' if self.is_high_earner() else 'No'}")


emp1 = Employee("Alice", 101, 45000)   
emp1.display()
emp1.add_bonus(6000)
emp1.display()
# emp2 = Employee("Bob", 102, 55000)
# emp2.display()
