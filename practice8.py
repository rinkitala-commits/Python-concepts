# #Q1 WAP to find the sum of first n numbers.....

# n = int(input("enter a number:"))  # using while loop

# sum = 0
# i = 1
# while i<= n :
#     sum += i
#     i += 1

# print("total sum =", sum)

# or
# n = int(input("enter a number:")) # using for loop
# sum = 0

# for i in range(1, n + 1):
#     sum += i

# print("total sum =", sum)

#Q2 WAP to find the factorial of first n numbers......

# n = int(input("enter a number:"))  #using for loop

# factorial = 1

# for i in range(1, n + 1):
#     factorial *= i

# print("total factorial = ", factorial)

#or

n = int(input("enter a number:"))  # using while loop

factorial = 1

i = 1
while i <= n:
    factorial *= i
    i += 1

print("total factorial = ", factorial)