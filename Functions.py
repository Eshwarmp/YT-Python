def add(a,b):
    sum = a+b
    print("The sum of two numbers is ",sum)

def bigger(a,b):
    if(a>b):
        print("First number is bigger.")
    elif(a==b):
        print("Both are equal.")    
    else:
        print("Second number is bigger.")  

def GeomMean(a,b):
    GeometricMean = (a*b)/(a+b)
    print("The Geometric Mean of two numbers",int(GeometricMean))

def lesser(a,b):
    pass #If we are not immediately defining the conditions of the function.          

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
bigger(a,b)
add(a,b)   
GeomMean(a,b) 