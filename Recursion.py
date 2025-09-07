# n = int(input("Enter the number to find the factorial of a number:"))
# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     else:
#         return n*factorial(n-1)
# c=factorial(n)    
# print("Factorial of the given number is ",c)

num = int(input("Enter the number: "))
def fib(num):
    if(num==1):
        return 0
    if(num==2):
        return 1
    else:
       return fib(num-1)+fib(num-2)
for i in range(1,num+1):       
    d=fib(i)
    print(d)        