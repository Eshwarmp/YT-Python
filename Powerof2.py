n = int(input("Enter non-negative integer: "))
count = 0
for i in range(10**4):
    if(n==2**i):
        count+=1
        break
    
if(count>0):
    print("True")
else:
    print("False")    
        