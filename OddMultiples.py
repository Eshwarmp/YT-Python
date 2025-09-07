i = int(input("Enter the number to start the loop: "))
if(i%2==0):
    i+=1
while True:
    if(i%9==0):
        break
    print(i)
    i+=2