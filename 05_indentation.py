#lets practice indentation and if condition in python

a= 5
b = 15
c = 20.5
print(a < b)
if a < b:
    print("a is less than b")
    if b < 20:
        print("b is also less than 20")
    if c < b:
        print("c is less than b")
    else:
        print("c is not less than b")
else:

    print("a is not less than b")
    print("a is not less than b")