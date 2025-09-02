#--------------------------------- Chapter - 12 set in python --------------------------------------------
# as same as list but only one difference is curley bracket{}

# create a set
integer_set = {1,2,3,}
print(integer_set)

mixed_set = {1,2.5,True,"hello"}
print(mixed_set)

# creat a empty set     -  syntax   set()
# wrong approach
set1 = {}
print(type(set1))
# right approach
set2 = set()
print(type(set2))


# adding items
months = {"jan","feb","mar"}
print(months)   

# add method  - add only one element
months.add("apr")
print(months) # output: random sequence

# update method - add more than one elements
months.update(["may","june"])
print(months) # output: sequence wise

# remove  items
# disacard()  method
months.discard("jan")
print(months)
# another one method is remove() - it works on particular set not on adding set.



# -----------------------set  union operations--------------------------------
a = {1,2,3,4,5}
b = {4,5,6,7,8} 
#print(a|b) # | this is pie operator
print(a.union(b)) # same 


# set intersection operations
print(a.intersection(b))


# set difference
print(a-b)
print(b-a)


# symmetric difference
print(a^b)
