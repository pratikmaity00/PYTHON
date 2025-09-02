#---------------------- Chapter - 10  if statement in python ---------------------------------
x = 10
y = 20

# if statement
if x<y:
    # body of if
    print("x is smaller than y")
elif x>y:
    # body of elif
    print("x is greater than y")
elif x == y:
    print("x is equal to y")
else:
    # body of else part
    print("the right value")


# wap to find to user is eligible for driving license or not.
user_age = int(input("enter your age: "))

if user_age>=18 and user_age<= 45:
    print("you are eligible for driving lisense")
elif user_age>45 and user_age<= 65:
    print("your agr is too high to chances are not so good to getting a driver licenses")
else:
    print("you are not eligible for a driving licenses")




# nested if statement
p = 4
if p>5:
    print("p is more than 5")
    # nested if
    if p>10:
        print("p is more than 10")
    else:
        print("p is not more than 5")
else:
    print("put wright value")    