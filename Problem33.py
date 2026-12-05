# Write a Python program to square and cube every number in a given list of integers using Lambda
numbers=[1,2,3,4]
squared=list(map(lambda x:x**2,numbers))
print(squared)
cube=list(map(lambda x:x**3,numbers))
print(cube)

# Write a Python program to count the even and odd numbers in a given list of integers using Lambda.
number=[1,2,3,4,5]
even_numbers=list(filter(lambda x:x%2==0,number))
print(even_numbers)
odd_number=list(filter(lambda x:x%2!=0,number))
print(odd_number)

# Write a Python program to add two given lists using map and lambda.
num1=[1,2,3,4,5]
num2=[6,7,8,9,10]
sum=list(map(lambda x,y:x+y,num1,num2))
print(sum)

#Write a Python program to sort tuples using Lambda.
tuple=(1,3,7,2,4,6,5)
tup_sort=lambda x:sorted(x)
print(tup_sort(tuple))