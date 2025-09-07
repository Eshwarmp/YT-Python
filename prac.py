# n = int(input("Enter the number to print its multiplication table: "))
# i = 1
# while i<=10:
#     print(n,"x",i,"=",n*i)
#     i+=1

# num = int(input("Enter the number to check whether it is odd or not: "))
# print("Even" if num%2==0 else print ("Odd"))    

# a = "adkshuelkj"
# ad= a[3:-3]
# print(ad)
# print(ad[-1]+ad[:-1])

# import random
# import string

# diff = ''.join(random.choices(string.ascii_lowercase,k=random.randint(2,6)))
# print(diff)

# n = 2
# print(n**2)

a = [1,2,2,3,4,6]
b = [4,5,6,7,8]
A = set(a)
B = set(b)
C = A.union(B)
D = list(C)
D.sort()
print(D)
