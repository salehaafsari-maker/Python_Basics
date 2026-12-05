# WAP to define a function for sum, difference, multiplication and division
def m(a,b):
    print(a+b)
    print(a-b)
    print(a*b)
    print(a/b)
m(30,12)

# WAP to print the even number from a range by defining functions
def test(a,b):
    even=[]
    for i in range(a,b+1):
        if i%2==0:
            even.append(i)
    print(even)
test(1,10)
    
# Write a Python function to find the maximum of three numbers.
def max_three(a,b,c):
    return max(a,b,c)
print(max_three(10,20,50))
# def num(a,b,c):
#     if a>b and a>c:
#         print("A is Max")
#     elif b>a and b>c:
#         print("B is Max")
#     else:
#         print("C is Max")
# num(12,78,23)

# Write a Python function to sum all the numbers in a list.
def sum_list(items):
    return sum(items)
print(sum_list([1,2,3,4,5]))
    
# Write a Python function to multiply all the numbers in a list.
def mul_list(items):
    res=1
    for x in items:
        res=res*x
    return res
print(mul_list([1,2,3,4]))

# Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
    fact=1
    for i in range(1,n+1):
        fact=fact*i
    return fact
print(factorial(5))

# Write a Python program to print the even numbers from a given list.
def even_list(items):
    res=[] #empty list
    for i in items: #loop for every number in list
        if i%2==0: #if even
            res.append(i) #add even to our list
    return res #return the final list
print(even_list([1,2,3,4]))