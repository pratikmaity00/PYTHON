#--------------------------------------- Chapter - 04 working with numbers in python -------------------------------------
# there are two types of number as  1.integer and 2.float

# ------ Getting the type of numericals value --------------
number1 = 15
number2 = 15.5
number3 = "20"
print(type(number1)) #output=int
print(type(number2)) #output=float
print(type(number3)) #output=str {between double "" everything is string data type}


#---------- Python number methods---------------------

# Rounding a number
# syntax - round(variable,ndigits)
pi = 3.14159265
two_decimals = round(pi,2)
print(two_decimals)


# Raising a number to a power
# sytntax - pow(base,exp)
x = pow(4,3) # same as 4*4*3
print(x)


# Getting absolute value
# non negative value # syntax - abs(number)
a = abs(-24)
print(a)


# Getting quotient and remainder
# syntax - divmod(number,number)
t = divmod(5,2)
print(t)