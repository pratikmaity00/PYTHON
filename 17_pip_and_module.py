#---------------------- Chapter - 17   pip & module in python --------------------------------

# math modules
import math
number1 = 2.0
result = math.ceil(number1)
print(result)


number2 = 30
result2 = math.cos(number2)
print(result2)

pi = math.pi
print(pi)


# date and time modules
import datetime
x = datetime.datetime.now()  # current date
print(x)

# only date
from datetime import date
y = date.today()
print(y)