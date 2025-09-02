#----------------------------------- Chapter - 06 user input in python ----------------------------------------------- 
name = input("Enter your name: ")  # input function returns always string
print(name)

num1 = input("Enter number one: ")
num2 = input("Enter namber second: ")
result = num1+num2 # in that case there are no addition happen only two numbers pair print
print(result)

# type conversion - datatype() str() float() bool()
num1 = input("Enter number one: ")
num2 = input("Enter namber second: ")
result = int(num1)+int(num2) 
print(result)
# or,
num1 = int(input("Enter number one: "))
num2 = int(input("Enter namber second: "))
result = num1+num2 
print(result)
