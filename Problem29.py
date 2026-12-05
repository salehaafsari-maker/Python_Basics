#Exercise 2: The Trailing Comma
is_a_tuple=("apple",)
not_a_tuple=(5)
print(type(is_a_tuple))
print(type(not_a_tuple))

#Exercise 3: Tuple Repetition
a=(1,2,"apple")
repeated=a*2
print(repeated)

#Exercise 4: Tuple Concatenation
tuple1= (1,2)
tuple2= (3,4)
combined=tuple1+tuple2
print(combined)

#Exercise 5: Tuple Slicing
numbers=(10,20,30,40,50,60,70)
print(numbers[1:4])#Extract itmes from 1 to 4 index
print(numbers[:3])#Omit 'start' to slice from the begining
print(numbers[3:])#Omit 'stop' to slice through to the end

#Exercise 6: Tuple Reversal
data=(10,20,30,40,50,60)
reversed_tuple=data[::-1]
print(reversed_tuple)

#Exercise 7: Counting
tuple=("apple",2,3,5,1,True,"apple",5,3,"apple","mango")
print(tuple.count("apple"))

#Exercise 8: Tuple Unpacking
a,b,c=(10,2.5,"Banana")
print(a)
print(b)
print(c)

#Exercise 9: The Swap Trick
a=60
b=90
a,b=b,a
print(a)
print(b)

#Exercise 10: Nested Tuple Access
nested_tuple=(1,2,3,"fruits",("Mango","Apple","Grapes","Banana"))
print(nested_tuple[4][1])