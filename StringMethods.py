#In Python Strings are immutable, however the string methods operate on existing string
# returns new string as a result.
a="Harry @@@"
print(a)
print(a.upper())
print(a.lower())
print(a.rstrip("@"))#It removes the special characters that are present only at last
print(a.replace("@","$"))#To replace the characters
print(a.split(" "))#Converts string into list
head = "introduction to python progRamminG" 
print(head.capitalize())#Tt makes first letter of the word as capital letter and 
#remaining as small letter.
center = "Welcome to Console."
print(len(center))
print(center.center(50)) #This moves the string about to 50 characters from the starting.
print(len(center.center(50)))
print(a.count("r"))#Returns the number of times the given character existed in string.
print(center.startswith("Welcome"))#Returns True when it starts with given string or
#character.
print(a.endswith("@@@"))#It checks whether the given string ends with given character
#or not, if yes returns True else False and also we can check this at particular index
print(center.endswith("to",3,10))
print(a.find("a"))#Find function gives the index of the first occurance of the given
# character, if it is not present then it returns -1
print(a.index("a"))#The index function and find function is one and the same but find 
#function returns -1 when the character is not present while index function throws an
#error
alnum="WelcomeToStringMethods"
print(alnum.isalnum())#This method returns True only when the string contains A-Z or 
#a-z or 0-9, it returns False when it contains spcial characters even the space also.
print(alnum.isalpha())#This method returns True only when the string contains A-Z or
#a-z, it returns False when it contains special characters and numbers also.
print(alnum.islower())#This method returns True only when all the characters of the 
#string are in lowercase.
print(alnum.isupper())#This method returns True only when all the characters of the 
#string are in uppercase.
print(alnum.isprintable())#This returns True only when all the characters are printable,
boy = "I am not printable\n"
print(boy.isprintable())#This returns false because of the presence of new line 
#character which can't be printable.
space = "     "
print(space.isspace())#This method returns True if there is a space present in the 
tab = " "
print(tab.isspace())#string, no matter it is from space or tab.
title = "This Is The Title"
print(title.istitle())#This method returns True only when all the words of the string
#starts with capital letter.
print(boy.swapcase())#This swaps the case of the characters in the string, if it is 
#uppercase then it turns into lowercase and viceversa.
print(center.title())#This makes the given string into title by making the first letter
#of each word as capital letter.
