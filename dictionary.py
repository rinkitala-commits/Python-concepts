# info = {
#     "name" : "Jhumarani Tala",
#     "age" : 21,
#     "is_adult" : True,
#     "subjects" : ["python", "C", "java"],
#     "topics" : ("dictionary", "set"), 
#     "marks" : 90.8
# }
# print(info)
# print(info["name"])
# print(info["topics"])
# print(info["subjects"])

# info["name"] = "rinki"  #overwrite
# info["surname"] = "Tala"
# print(info)

#nested dictionary.........

student = {
    "name" :"Jhumarani Tala",
    "subjects" : ["phy", "chem", "math","eng"], 
    "marks" : {
        "phy" : 98,
        "chem" : 76,
        "math" : 99,
        "eng" : 89,
    }
}
print(student["marks"])
print(student["marks"]["math"])