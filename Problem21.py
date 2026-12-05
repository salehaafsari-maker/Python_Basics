#Perform List Manipulation
list=[12,20,30,40,50]
print(list)
list[1]=200
print(list) # Change the second element of a list to 200 and print the updated list.
list.append(600)
print(list) # Add 600 at the end of a list and print the new list.
list.insert(2,300)
print(list) #Insert 300 at the third position (index 2) of a list and print the result.
list.remove(600)
print(list) #Remove Element (by value): Remove 600 from the list and print the list.
list.pop(0)
print(list) #Remove Element (by index): Remove the element at index 0 from the list print the list.

