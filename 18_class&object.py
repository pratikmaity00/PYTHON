#---------------------------- Chapter - 18   class and object ----------------------------------
# advance python

# clases create
class person:
    # body of this class
    #class properties
    first_name = "pratik"
    last_name = "maity"
    age = 19
person_obj = person() # class object
# accsess properties
firstname = person_obj.first_name
lastname = person_obj.last_name
age = person_obj.age

print("first name: ",firstname)
print("last name: ",lastname)
print("age: ",age)
