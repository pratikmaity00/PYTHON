#------------------------------------- Chapter - 07 Lists in python -------------------------------------------------
# List is a ordered container where we store more than one value or elemnts.

#create a list []
# pets = [] #empty list
pets = ["Dog","Cat","Horse"]
        # 0, 1, 2 postaive index
        # -3,-2.,-1 negative index
print(pets)


# Indexing 
print(pets[0]) # access the first element
print(pets[2]) # access the last element


# Negative indexing 
print(pets[-1])


# Range of indexes
# it gives multi elemet
print(pets[1:3])


# Adding items to a list

# append() method
pets.append("Elephant")
print("new list",pets)

# insert()  method
pets.insert(0,"Elephant") # basically it helps us where(particular point) we want to put or insert the new value.
print("new list2", pets)


# Deleting items from list

# pop()  -   deete from last of a list
pets.pop()
print(pets)

# remove()   -  specify what am i delete
pets.remove("Dog")
print(pets)

# Getting length  of list
print(len(pets)) # total numer of elements 


# Changing an item value
pets[1] = "Zebra" #it change the particular element
print(pets)

# extanding a list
num1 = [1,2,3]
num2 = [4,5,6]
num1.extend(num2) # [1,2,3,4,5,6]
print(num1)


# Check if an item exists -  True or False
# membership operator  - in, not in
country = ["India","Nepal","England","Srilanka"]
check_item = "England" in country
check_item2 = "England" not in country
print(check_item)
print(check_item2)
