# Exercise 2: Dictionary Operations
data={"name":"Saleha","age":26}
data["city"]="Bengaluru" #Adding a key pair
data["age"]=27 #Updating exsisting value
if "city" in data:
    print("city exsists!!!")
print(data)

# Exercise 3: Dictionary from Two Lists
keys= ["a","b","c"]
vals=[10,20,20]
res=dict(zip(keys,vals))
print(res)

# Exercise 4: Clear Dictionary
info = {"a":1, "b":2}
info.clear()
print(info)

# Exercise 5: Merge Dictionaries
a={"name":"Saleha","age":27}
b={"City":"Bengaluru","State":"Karnataka"}
a.update(b)
print(a) #c=a|b print(c)

# Exercise 6: Access Nested Dictionary
nest_dict={"Name":"Saleha","Details":{"Age":27, "Location":"Bengaluru"}}
print(nest_dict)
print(nest_dict["Details"]["Location"])

# Exercise 7: Access ‘history’ Key From a Nested Dictionary
nest_dict={
    "Name":"Saleha",
    "Details":{
        "Age":27,
        "Locatation":"Bengaluru",
        "History":{"joined":2024, "role":"QA"}
    }
}
print(nest_dict["Details"]["History"])

# Exercise 8: Initialize Dictionary with Default Values
keys={"a","b","c"}
default=0
res=dict.fromkeys(keys,default)
print(res)

# Exercise 9: Rename a Key of Dictionary
a={"name": "Saleha","age":27}
a["fname"]=a.pop("name")
print(a)

# Exercise 10: Delete a List of Keys
a={"name":"Saleha","age":27,"place":"Bengaluru","occupation":"IT"}
list=["age","place"]
for i in list:
    a.pop(i)
print(a)