#-------------------------------- Chapter 09 - funtion in python ------------------------------------------
# a group of statements that a perform a particular task. reuseable code                                         

# sytntax
'''
    def funtion_name(parameter):
        # code to be executed
'''

# print hello world by creating a function
# function declaration: where we create or execute the programme
def hello_world():
    #function body
    print("hello world!")

# function calling
hello_world()



# function parameters/arguments
# function declaration
def hello_world(name):
    #function body
    x = "hello" + name
    print(x)

# function calling
hello_world("Pratik")


# Write a program to print addition of two numbers using function.
def add_number(num1,num2):
    sum = num1 + num2
    print(sum)

add_number(10,20)
