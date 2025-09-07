#If-else statement basicallly works on conditional operators,
#any one of the statement will executes either if or else statement.

# n = int(input("Enter the number:\n"))
# if(n<0):
#     print("The given number is negative.")
# else:
#     print("The given number is positive.")   

num = int(input("Enter the age:\n"))
# if(num<0):
#     print("Age is negative. Enter age in positive way.")
# elif(num==0):
#     print("Age is zero. The kid is now born.")    
# else:
#     print("Age is positive.")   

if(num<0):
    print("Age is negative. Enter the age in positive way.")
elif(num>0):
    if(num>18 and num<60):
        print("You can vote and drive.")
    elif(num<18 and num>0):
        print("You are child")
    else:
        print("You are senior citizen of the country.")
else:
    print("Enter the number")        
