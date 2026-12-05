#Count the total number of digits in a number
num=int(input("Enter the numbers: "))
count=0
for digit in str(num):
    count = count+1
print(count)