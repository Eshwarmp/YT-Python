# The task is to remove the special character from the given string including the space.
a = input("Enter the string:")
result = ""
for ch in a:
    if ch.isalnum():
        result+=ch
print(result)        