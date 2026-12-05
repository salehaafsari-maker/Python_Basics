#Count Even and Odd Numbers
nums=[1,3,4,6,7,9,4,7]
even=0
odd=0
for num in nums:
    if num%2==0:
        even=even+1
    else:
        odd=odd+1
print(even)
print(odd)