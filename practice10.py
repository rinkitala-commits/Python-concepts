#Q1 write a recursive to calculate the sum of first n natural number..

def calc_sum(n):
    if (n == 0):
        return 0
    return calc_sum(n - 1) + n

print(calc_sum(10))

#Q2 write a recursive function to print all elements in a list..

def print_ele(list, idx = 0):
    if (idx == len(list)):
        return
    print(list[idx])
    print_ele (list, idx + 1)

nums = [67, 78, 45, 98, 23, 65, 90, 99, 89]
print_ele(nums)
