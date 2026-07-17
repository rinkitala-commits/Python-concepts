# abstruction

'''class Car():
    def __init__(self):
        self.acc = False
        self.brk = False
        self.clutch = False

    def start(self):
        self.acc = True
        self.clutch = True
        print("car started..")

car1 = Car()
car1.start()'''

# incapsulation means all code ..

#inheritance 
#single inheritance
'''class Car():
    color = "pussiya pink"
    @staticmethod
    def start():
        print("Car started..")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, name):
        self.name = name


car1 = ToyotaCar("fortuner")
car2 = ToyotaCar("prius")

print(car1.name)
car1.start()
print(car1.color)'''

#multi-level inheritance 

'''class Car():
    color = "pussiya pink"
    @staticmethod
    def start():
        print("Car started..")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, brand):
        self.brand = brand

class fortuner(ToyotaCar):
    def __init__(self, type):
        self.type = type

car1 = fortuner("diesel")
car1.start()
'''

#multiple inheritance

'''class A ():
    varA = "welcome to class A."

class B ():
    varB = "welcome to class B."

class C (A, B) :
    varC = "welcome to class C."

c1 = C()
print(c1.varC)
print(c1.varA)
print(c1.varB)'''

#super() method

'''class Car():
    def __init__(self, type):
        self.type = type

    @staticmethod
    def start():
        print("Car started..")

    @staticmethod
    def stop():
        print("Car stopped.")

class ToyotaCar(Car):
    def __init__(self, name, type):
        super().__init__(type)
        self.name = name
        super().start()

car1= ToyotaCar("fortuner", "electric")
print(car1.name)
print(car1.type)
car1.stop()'''

#@class method

'''class person():
    name = "Jhuma"

    #if we use simple method , only change current person name not the class person name..
    
    # def changename (self, name):
    #     self.name = name

    #for changing class person name we use @classmethod

    @classmethod
    def changename(cls, name):
        cls.name = name

p1 = person()
p1.changename("Rinki")
print(p1.name)
print(person.name)'''

#normal update method
'''class Student():
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        self.percentage = str(( self.phy + self.chem + self.math) /3 )+ "%"
        print("defining marks:")

    def calcPercentage(self):
        self.percentage = str(( self.phy + self.chem + self.math) /3 )+ "%"

std1 = Student(90, 87, 98)
print( "persentage:", std1.percentage)

std1.phy = 98
std1.calcPercentage()
print( "persentage:", std1.percentage)'''

#@propery decorater

'''class Student():
    def __init__(self, phy, chem, math):
        self.phy = phy
        self.chem = chem
        self.math = math
        print("defining marks:")

    @property
    def percentage(self):
        return str(( self.phy + self.chem + self.math) /3 )+ "%"


std1 = Student(90, 87, 98)
print( "persentage:", std1.percentage)

std1.phy = 98
print( "persentage:", std1.percentage)'''

#polymorphism
class Complex():
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showNumber(self):
        print(self.real, "i +", self.img, "j")

    def __add__(self, num2):
        newReal = self.real + num2.real
        newImg = self.img + num2.img
        return Complex(newReal, newImg)
    
    def __sub__(self, num2):
        newReal = self.real - num2.real
        newImg = self.img - num2.img
        return Complex(newReal, newImg)
    
    def __mul__(self, num2):
        newReal = self.real * num2.real
        newImg = self.img * num2.img
        return Complex(newReal, newImg)
    
    def __truediv__(self, num2):
        newReal = self.real / num2.real
        newImg = self.img / num2.img
        return Complex(newReal, newImg)
    
    def __mod__(self, num2):
        newReal = self.real % num2.real
        newImg = self.img % num2.img
        return Complex(newReal, newImg)

num1 = Complex(4, 6)
num1.showNumber()

num2 = Complex(5, 9)
num2.showNumber()

num3 = num1 + num2
num3.showNumber()

num4 = num1 * num2
num4.showNumber()

num5 = num1 - num2
num5.showNumber()

num6 = num1 / num2
num6.showNumber()

num6 = num1 %  num2
num6.showNumber()