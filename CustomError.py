# Used when the user try to raise an error when the thing is not going in a right way.

a = (input("Enter the number between 5 to 9: "))
try:
    if(a=="quit"):
        print("Good")
    elif(int(a)<5 or int(a)>9):
        raise ValueError ("Invalid input")
    else:
        print(a)
except ValueError as e:
    print(e)     
finally:
    print("I am finally")