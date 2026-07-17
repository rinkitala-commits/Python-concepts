'''class Student():
    name = "Jhuma"

s1 = Student()
# print(s1) # a object in class Student
print(s1.name)

s2 = Student()
print(s2.name)'''

'''class Car():
    color = "Pink"
    brand = "Mercedes"

car1 = Car()
print(car1.color)
print(car1.brand)'''

'''
# __init__ function (constructor)

class Student():

    #default consturctor..
    def __init__(self):
        pass

    # parameterized constructor
    def __init__(self, name, age, marks):
        # name, age, marks are atributes
        self.name = name
        self.age = age
        self.marks = marks
        print("adding new student :-")

s1 = Student("Jhuma", 21, 98)
print("name:", s1.name)
print("age:", s1.age)
print("marks:", s1.marks)

s2 = Student("Rinki", 20 , 96)
print("name:",s2.name)
print("age:", s2.age,)
print("marks:", s2.marks)
'''

'''class Student():
    college_name = "SUV"  #class.attr
    stream = "B.TECH"
    name = "jhuma"

    def __init__(self,name):
        self.name = name  #obj.attr
        print("adding new student:")

s1 = Student("karan")
print(s1.name)  # always print obj.attr > class.attr
print(s1.college_name)
'''


'''
# normal methods

class Student():
    college_name = "SUV" 
    stream = "B.TECH"
    name = "jhuma"

    def __init__(self,name, age):
        self.name = name  
        self.age = age
        print("adding new student:")
    
    def welcome(self):
        print("welcome :", self.name)

    def get_age(self):
        return self.age
           
s1 = Student("jhuma", 21)
s1.welcome()
print("age=",s1.get_age())
'''
# static methods

class Student():
    
    @staticmethod
    def print_hello():
        print("welcome")

    def __init__(self, name):
        self.name = name

s1 = Student("Jhuma")
s1.print_hello()
print(s1.name)
        