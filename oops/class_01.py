class Employee:
    company = "Asus"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"the name is {self.name}, salary is {self.salary}"
    
    def __repr__(self):
        return f"Name: {self.name}, Salary: {self.salary}"
    
    def display_employee(self):
        print(f"Name: {self.name}, Salary: {self.salary}")

    @property
    def first_name(self):
        return self.name.split()[0]
    
    @first_name.setter
    def first_name(self, first_name):
        self.name = f"{first_name} {" ".join(self.name.split()[1:])}"
    
    @staticmethod
    def average(a, b):
        return (a + b) / 2
    
    @classmethod
    def print_comp(cls):
        print(f"Company: {cls.company}")

    @classmethod
    def change_comp(cls, new_comp):
        cls.company = new_comp

    


emp1 = Employee("Alice Nath Gupta", 50000)
print(emp1)
print(repr(emp1))



# print(emp1.average(1,2))
# emp1.print_comp()
# emp1.change_comp("Tesla")
# emp1.print_comp()