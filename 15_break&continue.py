#----------------------- Chapter - 15  braek & continue in python ---------------------------------------------

# break statement
animal = ["tiger","dog","cat"]
for pet in animal:
    if pet == "dog":
        break
    print(pet)


# continue statement
animal = ["tiger","dog","cat"]
for pet in animal:
    if pet == "dog":
        continue
    print(pet)
    