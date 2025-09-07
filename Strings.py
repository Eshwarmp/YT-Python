#Strings in python is like a array of characters.
# name = "Eshwar"
# print("My name is ",name,"\t")
# about = '''
# I am 20 years old.
# I am studying in NMIT, 
# Bengaluru.'''
# print(about) #Multiline string casting 
# print('My branch is "ISE".')
# print("My branch is \"ISE\".") #using escape sequence characters to print double quotes
# print(name[2])
# num = "12336"
# # print(type(num))
# for i in num:
#     print(i)
# for ch in about:
#     print(ch)   

#String slicing:
names = "Karantaka,Kerala"
print(len(names))
print(names[0:9])#This is same as the next line.
print(names[:9])
print(names[:])#This prints the entire string.
print(names[:-7])#This is same as the next line.
print(names[:len(names)-7])
print(names[-9:-5])
#Negative slicing is nothing but length of string minus of the given index.
