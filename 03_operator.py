#---------------------------------------- CHAPTER  -  03 OPERATOR IN PYTHON --------------------------------------------------
# Operator: In python pogramming, opertaor are used to perform operations on values and variables. These are standard symbols used for the purpose of logical and arithmetic operations.
# 1+3("+"is the operator)
# There are six types of operators in below.........


#---------- Arithmetic operator
print(2+4) # addition
print(2-4) # substarction
print(2*4) # multiplication
print(7/4) # division
print(2**4) # exponentiation/square
print(2%4) # remandier(bhagsesh)
print(7//4) # floor division(this used to remove the decimal number after doing division)


#---------- Assignment operator
x = 4
y = 3
x += y # x = x+y
print(x)
# same for all type of callculation ex: = += -= etc


#---------- Comparison operator
# Basically it compares between two variables and give the output True or False
# ==,!=,<,>,<=,>=
p = 10
r = 20
compare = p>r # greater than operator
compare = p<r # less than
compare = p<=r # less than equal
compare = p>=r # greater than equal
compare = p==r # equality
compare = p!=r # not equal
print(compare)


#---------- Logical operator
# ex: and, or, not  {it compare two conditions and gives the output True or False}

'''logicaol and
---truth table 
   TT = True
   TF = False
   FT = False
   FF = False
   '''
o = 23
i = 12
logical_and = o>i and o==i
#True and False
#output = False
print(logical_and)

'''logicaol or
---truth table 
   TT = True
   TF = True
   FT = True
   FF = False
   '''
o = 23
i = 12
logical_or = o>i or o==i
#True and False
#output = True
print(logical_or)

'''logicaol not
True = False
False = True
'''
o = 23
i = 12
logical_not = not o>i 
#True 
#output = False
print(logical_not)


#------- Identity oprator


#------- Membership oprator

