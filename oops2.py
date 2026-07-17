'''#del keyword..
class Student():

    def __init__(self, name):
        self.name = name

s1 = Student("jhuma")
print(s1.name) 

# del s1.name
# print(s1.name)

s2 = Student("rinki")
print(s2.name)
# del s1
print(s1)'''

#private methods & attributes..
'''class Account():

    def __init__(self, acc_no, acc_password):
        self.acc_no = acc_no
        self.__acc_password = acc_password

    def reset_password(self, value):
        print(self.__acc_password)
        return value

    def __reset_password(self):
        print(self.__acc_password)

acc1 = Account(12345, "asdfg")
print(acc1.acc_no)
# print(acc1.__acc_password) # cannt print cause the attribute is private
print(acc1.reset_password("kill"))
print(acc1.__reset_password())  # cannt print cause the method is private'''

class Person():
    __name = "Python"

    def __print_hello(self):
        print("hello there !")

    def welcome(self):
        self.__print_hello()

 # welcome can access __print_hello()

p1 = Person()
print(p1.__name)
#p1.print_hello()
p1.welcome()