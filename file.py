# reading a file...

# f = open("demo.txt", "r")
# data = f.read()
# # data = f.read(6)
# print(data)

# line1 = f.readline()
# print(line1)

# line2 = f.readline()
# print(line2)
# f.close()

#writing a file..

# f = open("demo.txt", "w")
# f.write("i also want to learn java.") # overwrites entire file.
# f.close()

# appending..
# f = open("demo.txt", "a")

# # f.write("from apnacollege.")  #writes at end of the file
# f.write("\nIn youtube channel.")
# f.close()

# creating a new file..
# f = open("sample.txt", "w")
# f.close()

#read and write operation..
# f = open("demo.txt", "r+")
# f.write("future") #overwrite in front of the file
# print(f.read()) #after the new write
# f. close()

#write and read operation..
#if we want to read the function at first we cant cause the file will be empty.we have to
#   write somthing to read..
# f = open("demo.txt" , "w+")
# print(f.read())
# f.write("hi im Jhuma")
# f.close()

# #read and append operation..
# f = open("demo.txt", "a+")
# print(f.read())
# f.write(" a student.") #overwrite at end of the file
# f.close()

#with syntax..
# with open("demo.txt", "r") as f :
#     print(f.read()) 
    # if we use with syntax we dont have to close the file

# with open("demo.txt","w") as f :
#     f.write("new data")

# deleting a file..

import os

os.remove("sample.txt")  #deletes the file