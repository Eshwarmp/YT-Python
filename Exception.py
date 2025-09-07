# a = input("Enter the number to print its multiplication table: ")
# print(f"The multiplication table of {a} is ")
# try:
#     for i in range(1,11):
#         print(f"{int(a)} x {i} = {int(a)*i}")
# except Exception as e :
#     print(e) 

# and also we can handle multiple exceptions
try:
    num = int(input("Enter the number:"))
    print(num)   
    li = [4,3.3]
    print(li[num])
except ValueError as e:
    print(e)   
except IndexError as e:
    print(e)      
print("I am always executable")