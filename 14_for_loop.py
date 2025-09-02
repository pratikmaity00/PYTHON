#--------------------------- Chapter - 14   foor loop in python -------------------------------------

'''
    for variable in sequence:
        statement
'''

# looping through a list using for loop
my_friend = ["rohit","mohit","sayan"]
for friend in my_friend:
    # for loop body
    print(friend)  # to itiriate the elements of a list


# looping through a string using for loop
my_name = "pratik"
for string in my_name:
    print(string)


# the range() function
for i in range(10):
    print(i)

# print hello world 8 times using range function
for x in range(8):
    print("hello world")


# nested for loop
animal = ["tiger","dog"]
sound = ["roar","meow"]

for i in animal:
    #body of i for loop
    for j in sound:
        # body of nested j for loop
        print("the " + i + " " + j)
