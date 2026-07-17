#Q1 WAF to print the length of a list...

cities = ["kolkata ", "contai", "barracpore", "barasat", "howrah","digha"]
nums = [1, 3, 56, 45, 23, 89, 54, 65]

def print_len(list):
    print(len(list))

# print_len(cities)
# print_len(nums)

#Q2 WAF to print the elements of a list in a single line...

# cities = ["kolkata", "contai", "barracpore", "barasat", "howrah","digha"]
# nums = [1, 3, 56, 45, 23, 89, 54, 65]

# #logic--
# # print(nums[6] , end=" ")  # but happening is end=\n
# # print(nums[7])

def print_ele(list):
    for item in list:
        print(item, end=" ")

# print_ele(nums)
# print_ele(cities)

# Q3 WAF to find the factorial of n...

def cal_fact(n):
    factorial = 1

    for i in range(1, n + 1):
        factorial *= i

    print("total factorial = ", factorial)

# cal_fact(4)
# cal_fact(8)

#Q4 WAF to convert USD to IND..

def converter(usd_val):
    inr_val = usd_val * 83
    print(usd_val,"USD =", inr_val, "INR")

# converter(2)

# check if the number is odd or even..

def num_type(n):
    if (n % 2 != 0):
        print("the number is odd.")     
    else:
        print("the number is even.")

num_type(8)
num_type(7)
converter(20)
cal_fact(7)
print_ele(nums)
print_len(nums)
