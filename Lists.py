# # Lists is the datatype in which the multiple values are stored in a ordered manner.
# # Elements are separeted by commas and enclosed within the square brackets.
# # List is mutable, which means we can change the values even after the creation.
# # Even we can store different type of values in the list.

# Marks = ["Eshwar",70,84,86,98]
# print(type(Marks))
# print(Marks[0]) # Accessing the values using the index.
# Marks.append(85)
# print("Initial List",Marks)
# print("List after appending",Marks)
# Marks[1]=99
# print("List after modifing the value",Marks)

# # We can access the values using negative index also

# print(Marks[-3])
# print(Marks[len(Marks)-3]) # Both are same

# # We can check whether the element is present in the list or not by using the keyword in 
# if 98 in Marks:
#     print("Yes")
# else:
#     print("No")

num = [0,1,2,3,4,5,6,7,8,9]
print(num)
print(num[:]) # Prints the whole list
print(num[::2]) # Getting only elements that are present at even indices
print(num[1::2])# Getting only elements that are present at odd indices
# Above thing can be done through negative indices also.
       