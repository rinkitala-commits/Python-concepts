'''Create student class that takes name & marks if 3 subjects as arguments in constructor.
Then crete a method to print the average.'''

class Student():

    def __init__(self, name, marks = ["phy", "chem", "math"]):
        self.name = name
        self.marks = marks
        print("result of a student:")

    def get_avg(self):
        sum = 0
        for val in self.marks:
            sum += val
        print("hi", self.name , "your avg makrs is:", sum/3)


s1 = Student("jhuma", [98, 87, 90])
s1.get_avg()

s1.name = "Rinki"
s1.get_avg()

s1.marks = [90, 90, 90]
s1.get_avg()