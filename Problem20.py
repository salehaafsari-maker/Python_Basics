#Sum and Average of All Numbers in a List
a=[22,45,65,32,45]
sum=0
count=len(a)
for i in a:
    sum=sum+i
    avg=sum/count
print(sum)
print(avg)