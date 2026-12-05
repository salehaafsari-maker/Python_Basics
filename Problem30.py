# Exercise 2: Clear All Elements
a={0,1,True,False,55,55,3.7,3.5,3.7,"Saleha"}
a.clear()
print(a)

# Exercise 3: Find the Length of a Set
print(len(a))

# Exercise 4: Check if a Set is Empty
if(len(a)==0):
    print("Empty")
else:
    print("Not Empty")
    
# Exercise 5: Union of Sets
set1={12,14,15}
set2={15,16,13}
unionset=set1|set2
print(unionset)

# Exercise 6: Intersection of Sets
intersectionset=set1&set2
print(intersectionset)

# Exercise 7: Difference of Sets
Different_set=set1-set2
print(Different_set)

# Exercise 8: Symmetric Difference
SymmetricDiff=set1 ^ set2
print(SymmetricDiff)

# Exercise 9: Find Max and Min
print("Max:", max(set1))
print("Min:", min(set2))

# Exercise 10: Sum of Set Elements
print(sum(set1))