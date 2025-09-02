#----------------------------------------- Chapter  -  05 working with string in ptyhon-------------------------------------
# string: sequence of few characters using "" double quote.   ex: "pratik" is a string


# single or double quotes
text = 'Hi i am Pratik, I love "python" programming'
print(text)


# Multi-line string
# use triple sinle quotes
text2 = '''Python is fun to learn,
python is one of the easy language.'''
print(text2)


# Concatenating string
# to add two string
a = "hello "
b = "world"
c = a+b
print(c)


# ------ Accessing part of a string -----------
# to determine a particular character

# Indexing
# for single charcter
text3 = "I love python"
print(text3)
# prints the  1st charcter of the above text ?
print(text3[0])


# Slicing
# for multi charcter
text4 = "Python lover"
print(text4[2:5]) #text[start index:ending index]


#-------------- String methods---------------


# Capitalize string
# first letter capital 
# syntax - variable.capitalise()
name = "pratik"
capital = name.capitalize()
print(capital)

# Convert to upper case
# all letters are capitalize
# syntax - variable.upper()
upper = name.upper()
print(upper)

# Convert to lower case
# all letters are small there
# syntax - variable.lower()
lower = name.lower()
print(lower)

# Get the length of a string
# to define number of characters
print(len(name))

# Replacing parts of string
# syntax - variable.replace("old","new")
text5 = "hello world"
replace = text5.replace("world","guys")
print(replace)
