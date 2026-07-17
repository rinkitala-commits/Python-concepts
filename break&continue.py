#break
# i = 1
# while i <= 10 :
#     if (i == 7):
#         break
#     print(i)
#     i += 1
# print("end of loop.")

# nums = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)

# x = int(input("enter a number:"))

# i = 0  #  initialization
# while i < len(nums):
#     if (nums[i] == x):
#         print("found at idx",i)
#         break
#     else:
#         print("finding.")
#     i +=1
# print("end of loop.")


#comtinue

i = 1
while i <= 10 :
    if (i%2 != 0):
        i += 1
        continue  #skip
    print(i)
    i += 1