#Q1...
'''class Circle():
    def __init__(self, radius):
        self.radius = radius

    def Area(self):
        return (22/7) * self.radius ** 2
        
    def Perimeter(self):
        return 2 * (22/7) * self.radius
        

c1 = Circle(21)
print(c1.Area())
print(c1.Perimeter())'''

#Q2.......
'''class Employee():
    def __init__(self, role, department, salary):
        self.role = role
        self.department = department
        self.salary = salary

    def showDetails(self):
        print("Role =", self.role)
        print("department =", self.department)
        print("Salary =", self.salary)

class Engineer(Employee):
    def __init__(self,name, age):
        self.name = name
        self.age = age
        super().__init__("Engineer", "IT", 60000)

e1 = Engineer("jhuma", 21)
e1.showDetails()
    '''

#Q3......
class Order():
    def __init__(self, item, price):
        self.item = item
        self.price = price

    def __gt__(self, odr2):
        return self.price > odr2.price
        

odr1 = Order("sprite", 100)
odr2 = Order("chips", 15)

print(odr1 > odr2) 
