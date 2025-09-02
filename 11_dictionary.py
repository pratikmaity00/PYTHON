#------------------------------------- Chapter - 11 dictionary in python ----------------------------

'''
dictionary_name = {
    key.value,
    key.value,
}
'''

# creating a dictionary
person = {
    "first_name":"pratik",
    "last_name":"maity",
    "age":30
}
print(person)


# accessing item
# sytax: dictionary[key]
x = person["first_name"]
y = person["last_name"]
z = person["age"]
print("first name: ",x)
print("last name:",y)
print("age:",z)

#a = person["hobby"]
#print(a) 
# # syntax error
# N.B: which key are input, those key are access only.

# get() method
get_method = person.get("first_name")
print(get_method)


# adding new items
person["hobby"] = "playing cricket"  # dic[key] = value
print(person)

# changing an item's value
person["first_name"] = "barnali"
print(person)

# removing an item
# pop() method
person.pop("age")
print(person)

# nested dictionary
employee_data = {
    # nested dict
    "manager":{
        "name":"pratik",
        "age":"19",
    },
    "programmer":{
        "name":"roahn",
        "age":23,
    },
    "salary":{
        "manager_salary":750000,
        "programmer_salary":50000,
    }
}
# print manager name and age
print("manager name is: ",employee_data["manager"]["name"],
      "age is: ",employee_data["manager"]["age"])
# \n to get new line for print
