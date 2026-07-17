# function defination

# def cal_sum(a, b):  # a, b are called parameters
#     sum = a + b
#     print(sum)
#     return sum

# cal_sum(54, 87)   #cal_sum(54, 87) is called function call
# cal_sum(65, 5)   #65, 5 are called arguments
# cal_sum(5, 45)

# def print_hello():
#     print("hello world")

# print_hello()
# output = print_hello()
# print(output)  #none (returns nothing)

#find average of 3 numbers

# def average(a, b, c):
#     sum = a + b + c
#     avg = sum / 3
#     print(avg)
#     return avg

# average(5, 5, 5)
# average(7, 8, 5)
# average(99, 97, 90)

#print function..
# print("jhumarani Tala")  #sep = ""
# print("rink tala")  # end = "\n"
# print("jhumarani Tala", end=" ")
# print("rink tala")

# default parameters..

def cal_multi(a , b =6): #assign value from last
    print(a * b)
    return a * b

cal_multi(7)