#Calculate sum of all numbers from 1 to a given number
i=1
num= int(input("Enter the number:"))
sum=0
while i<=num:
    sum=sum+i
    i+=1
print(sum)