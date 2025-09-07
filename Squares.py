print("The task is to print the square numbers of first n natural numbers:")
n = int(input("Enter the n value: "))
num = 1
# i = 2
if(n<=0):
    print("Enter positive integer")
while(n>0):
    sol = num**2
    if(sol>n):
        break
    print(sol,end = " ")
    num+=1