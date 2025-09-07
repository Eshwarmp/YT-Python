# Finally : which means always executable whether the error occured or not.
# It is most likely for the purpose of closing the file.

i = 0
while i<11:
    try:
        print(i) 
        
        # See here, after printing 1, the loop has to be terminated because
        # of the break statement, but after 1, it prints "I am finally", because it
        # is under the finally keyword. 

        i+=1
        if i==2:
            break
    except:
        print("I am exception")
    finally:
        print("I am finally")

# The same thing happens in function also
def fun():
    try:
        n = int(input("Enter the number: "))
        print("Even" if n%2==0 else "odd")
        return 1   
    except ValueError as e:
        print(e)
        return 0
    finally:
        print("I am always executable")    
x=fun()
print(x)         

# In function as soon as the return statement executed the function will be stopped,but
# here as we used the finally block, even though the return statements are executed 
# the finally block will also executes and this is the special feature about finally block.