class Employee:
    def __init__(self,role,dept,salary):
        self.role = role
        self.dept = dept
        self.salary = salary

    def showDetails(self):
        print("role =", self.role)
        print("dept =", self.dept)
        print("salary =", self.salary)

class Enginer(Employee):
    def __init__(self,name,age):
        self.name = name
        self.age = age
        super().__init__("Enginer","Manager","150,000")

engg1 = Enginer("Bill Gates",45)
engg1.showDetails()
