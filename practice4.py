#WAP to ask the user to enter names of their 3 favorite movies & store them in a list....

# movies = []
# mov1 = input("Enter 1st movie:")
# mov2 = input("Enter 2nd movie:")
# mov3 = input("Enter 3rd movie:")

# movies.append(mov1)
# movies.append(mov2)
# movies.append(mov3)

# print(movies)

#WAP to check if a list contains a palindrome of elements...

# list = [2, 2, 1]

# copy_list= list.copy()
# copy_list.reverse()

# if (copy_list == list):
#     print("palindrome.")
# else:
#     print("not palindrome.")

#WAP to count the number of students with the "A" grade .......

# grade = ("C","D","A","A","B","B","A")

# grade_A = grade.count("A")
# print("The number of students with grade 'A':",grade_A)

# store the above values in a list & sort them from "A" to "D"...

list = ["C","D","A","A","B","B","A"]

list.sort()
print(list)