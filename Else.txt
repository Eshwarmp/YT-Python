# Else statements can be used with for and while loops also.
ch = ()
for i in ch:
    print("Yes")
else:
    print("No")   

for i in range(6):
    print(i)
    if(i==4):
        break # In this case the else part is not executed as the loop is breaked.

else:
    print("Out of range")     

# Even in the case of while-loop also
print("\nWhile Loop")
n=0
while n<7:
    print(n)
    n+=1
    if n==4:break
else:
    print("I am else of while")  # Here also the else part will not execute because 
    # the while loop is breaked in some specific condition. 

    
      