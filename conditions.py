# light = "blue"

# if(light == "red"):
#     print("stop")
# elif(light == "green"):
#     print("go")
# elif(light == "yellow"):
#     print("wait")
# else:
#     print("Light is broken.") # when both(if & elif condition is False.)
    
# num = 6
# if(num>2):
#     print("greater than 2") # IF the if condition is False then check elif condition
# elif(num>5):
#     print("greater than 5")

# age = 12
# if(age>=18):
#     print("CAN VOTE.") #indentation = proper space  
# else:
#     print("CANNOT VOTE.") 


# marks = int(input("enter your marks:"))

# if(marks>=90):
#     print("Your grade is'A'")
# elif(90>marks>=80):
#     print("Your grade is'B'")
# elif(80>marks>=70):
#     print("Your grade is'C'")
# else:
#     print("Your grade is'D'")


# #nesting.....
age = int(input("enter your age:"))

if(age>=18):
    if(age>=70):
        print("cannot drive.")
    else:
        print("can drive.")
else:
    print("CANNOT DRIVE.")