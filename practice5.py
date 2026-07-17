# Q1 store following word in a python dictionary..

# dict = {
#     "table" :["a piece of furniture","list of facts & jigures"],
#     "cat" :"a small animal"
# }

# print(dict)

# Q2 you are given a list of subjects for students.Assume one classroom is required for one subject.How many classrooms are needed by all student.


# subjects = {"python", "java", "C++", "python","javascript" "java","python",
#              "java","C++", "C"
#              } 
# number_of_classrooms = len(subjects)

# print(" required number of classrooms:",number_of_classrooms)

# # Q3 wap to enter marks of 3 subjects from the user and store them in a dictionary....

# marks= {}

# m1 = int(input("enter phy marks:"))
# marks.update({"phy" : m1})

# m1 = int(input("enter chem marks:"))
# marks.update({"chem" : m1})

# m1 = int(input("enter math marks:"))
# marks.update({"math" : m1})

# print(marks)

# figure out a way to store 9 & 9.0 as separate values in the set...

values = {9, "9.0"}
print(values)   # without built-in data type

values = {
    ("int", 9),
    ("float", 9.0)
}
print(values)   #with built-in data type
