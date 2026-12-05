#Count the total number of digits in a number
i=int(input("Enter the number:"))
count=0
while i!=0:
    i=i//10
    count+=1
print(count)