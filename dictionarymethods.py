info = {
    "name" : "Jhumarani Tala",
    "age" : 21,
    "is_adult" : True,
    "subjects" : ["python", "C", "java"],
    "topics" : ("dictionary", "set"), 
    "marks" : {
        "python" : 67,
        "C" : 66,
        "java" : 55
    }
}

# print(info.keys())  #nested keys does not returns
# print(len(info))
# print(list(info.keys()))

# print(info.values())   returns nested values
# print(list(info.values())) 
# print(len(list(info.values())) )

# print(info.items()) 
# print(list(info.items())) 
# pairs  = list(info.items())
# print(pairs[3]) 

# print(info["name"])
# print(info.get("name"))

#but if we print...
# print(info["name1"])  # gives error
# print(info.get("name1")) # no error -> none 


info.update({"city" : "kolkata"})  #new dictionary
print(info)


