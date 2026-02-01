# A function is a block of code that only runs when it is called. 
# You can pass data, known as parameters, into a function.
#  A function can return data as a result.
# In Python a function is defined using the def keyword:

# lets define a function

# def my_function():
#     print("Hello from a function")
# # call the function
# my_function()


# def aoa():
#     print("Asalam o Alaaikum, all the way from london")
# aoa()

# def aoa(name):
#     print("Asalam o Alaaikum, " + name)
# aoa("Ali")
# aoa("Ameer")     



# def aoa(name = "khuda k banday"):
#     print("Asalam o Alaaikum, " + name, "!", "How are you?")
# aoa()
# aoa("Azam")
# aoa("Awais")   # if we do not pass any argument it will take default value



# # Return Values from a function
# # To let a function return a value, use the return statement:
# def my_function(x):
#     return 5 * x    
# print(my_function(3))
# print(my_function(5))

# def square(num):
#     return num * num
# square(4)
# print(square(4))

# # we can also write the function 
# def square(num):
#     return num * num
# print(square(4))



#Recursion in Python
# Recursion is a common mathematical and programming concept. It means that a function calls itself.
# This has the benefit of meaning that you can loop through data to reach a result.
# The developer should be very careful with recursion as it can be quite easy to slip into writing
# a function which never terminates, or one that uses excess amounts of memory or processor power.
# In Python, recursion is implemented by defining a function that calls itself.

# def factorail(n):
#     if n == 1:
#         return 1
#     else:
#         return n * factorial(n - 1)
# print(factorail(5))
# # print(factorail(6))
# # print(factorail(7))


# lamda function
# A lambda function is a small anonymous function.
# A lambda function can take any number of arguments, but can only have one expression.
# Syntax
# lambda arguments : expression
# The expression is executed and the result is returned:
# x = lambda a : a + 10
# print(x(5))   # 5 is passed to a and a+10 is returned
# y = lambda a, b : a * b
# print(y(5, 6))   # 5 is passed to a and 6 is passed to b and a*b is returned
# z = lambda a, b, c : a + b + c
# print(z(5, 6, 2))   # 5 is passed to a and 6 is passed to b and 2 is passed to c and a+b+c is returned
# def myfunc(n):
#     return lambda a : a * n   
# mydoubler = myfunc(2)   # n is 2
# print(mydoubler(11))    # a is 11 and a*n is returned
# mytripler = myfunc(3)   # n is 3
# print(mytripler(11))    # a is 11 and a*n is returned

x = lambda a: a/2
print(x(10))   # 10 is passed to a and a/2 is returned



x = lambda a, b: a*b
print(x(2,8))   # 2 is passed to a and 8 is passed to b and a*b is returned
y = lambda a, b, c: a + b + c
print(y(2,8,4))   # 2 is passed to a and 8 is passed to b and 4 is passed to c and a+b+c is returned    
def myfunc(n):
    return lambda a : a * n
mydoubler = myfunc(2)   # n is 2
print(mydoubler(11))    # a is 11 and a*n is returned   
mytripler = myfunc(3)   # n is 3
print(mytripler(11))    # a is 11 and a*n is returned
