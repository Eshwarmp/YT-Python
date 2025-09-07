a = int(input("Enter the first number\n"))
b = int(input("Enter the second number\n"))
while(True):
    print("Enter the choices:")
    print("Choice-1 for Addition:")
    print("Choice-2 for Subtraction:")
    print("Choice-3 for Multiplication:")
    print("Choice-4 for Division:")
    print("Choice-5 for Modulus:")
    print("Choice-6 for Exponential:")
    choice = int(input("Enter your choice:"))
    if(choice==1):
        print("The addition of", a, "and",b,"is",a+b,"\n")
    elif(choice==2):
        print("The subtraction of",a,"and",b,"is",a-b,"\n")  
    elif(choice==3):
        print("The product of",a,"and",b,"is",a*b,"\n")
    elif(choice==4):
        print("The division of",a,"and",b,"is",a/b,"\n")  
    elif(choice==5):
        print("The modulus of",a,"and",b,"is",a%b,"\n")
    elif(choice==6):
        print("The exponential of",a,"and",b,"is",a**b,"\n")                
