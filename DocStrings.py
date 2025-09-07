# DocStrings helps us to understand the function,methods,class or modules properly.
# It should be mentioned just above the function body.
# DocStrings are not the comments because they are not get ignored by the interpreter and can be printed.
# like comments. It gives the brief description about the function,class,methods or modules.
def square(n):
    '''Takes integer n, returns square of n''' #This is the example of DocString
    print("Square of",n,"is",n**2)
square(5)
print(square.__doc__)


 