num = int(input("Enter the starting number to print: "))
while True:
    if(num%3==0 and num%5==0):
        print("End of the loop")
        break
    if(num%3 == 0):
        num+=1
        continue
    if(num%5 == 0):
        num+=1
        continue
    print(num)
    num+=1