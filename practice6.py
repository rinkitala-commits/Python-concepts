# #Q1 = print numbers from 1 to 100 using while loop....

# i = 1
# while i <= 100 :   # stopping condition
#     print(i)
#     i += 1

#Q2 = print numbers from 100 to 1 using while loop....

# i = 100
# while i >= 1:  # stopping condition
#     print(i)
#     i -= 1

#Q3 print the multiplivation table of a number n ....

# n = int(input("enter a number:"))
# i = 1
# while i <= 10:
#     print(n*i)
#     i +=1

#Q4 print the elements of the following list using loop ...
 
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
# i = 1
# while i<=10:
#     print(i*i)
#     i += 1

# #OR..
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

#traverse
# idx = 0
# while idx < len(nums):   
#     print(nums[idx])            #  like  ex.  print(nums[3])
#     idx +=1


# Q5 Search for a number x in this tuple using loop...

nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

x = int(input("enter a number:"))

i = 0  #  initialization
while i < len(nums):
    if (nums[i] == x):
        print("found at idx",i)
    else:
        print("finding.")
    i +=1