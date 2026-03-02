#5)EMPLOYEE SALARY SYSTEM (INHERITANCE+POLYMORPHISM)
class employee:
    def __init__(self,name,base_salary):
        self.name=name
        self.base_salary=base_salary
    def calculate_salary(self):
        return self.base_salary
class manager(employee):
    def calculate_salary(self):
        return self.base_salary+10000
class developer(employee):
    def calculate_salary(self):
        return self.base_salary+5000
class intern(employee):
    def calculate_salary(self):
        return self.base_salary-2000
employees=[manager("Rahul",50000),developer("Anita",40000),intern("Kiran",18000)]
for emp in employees:
    print(emp.name, "Salary:",
          emp.calculate_salary())