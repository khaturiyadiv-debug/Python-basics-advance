#stores data in key value pair
stud = {"name": "rahul","age": 20,"marks": 85}

#mutable,insertion order, keys must be unique and hashable
#accessed by keys not indexes

#creating dict using constructor
person = dict(name="riya", age=20)

#creating from pairs
marks = dict([("maths", 90), ("physics", 85)])

#accessing values in dict
print(stud["name"])

#get method
# accessing keys [] gives key error when key not present but get method gives None 
print(marks.get("maths"))
# we can also provide default message if key not found in get method
print(stud.get("grade", "Not assigned"))

# Add a new key
stud["branch"] = "AI-ML"

# Update an existing key
stud["age"] = 20
print(stud)

# using update method i the key exists, its value is updated.
#  Otherwise, a new key-value pair is added.
stud.update({"age": 22,"city": "Indore"})

#***********************REMOVING VALUES***************************************
#pop(key)	Removes key and returns its value
age = stud.pop("age")
print(age)

#popitem()	Removes and returns the last inserted pair
print(stud.popitem())

#del	Deletes a key ,if key not inserted then it will delete whole dict
del stud["marks"]
print(stud)

'''
keys()	Returns all keys
values()	Returns all values
items()	Returns key-value pairs
'''

print(stud.keys())
print(stud.values())
print(stud.items())

prize={}
prize.setdefault((50,600,700,800),56)
print(prize)
