#Q1 print the elements of the following list using for loop...
# nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# for el in nums:
#     print(el)

#Q2 Search for a number x in this tuple using loop...


nums = [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

x = int(input("enter a number:"))

idx = 0
for el in nums :
    if(el == x):
        print("FOUND ELEMENT AT IDX.",idx)
    idx +=1