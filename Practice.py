for i in range (10):
    ch = input("Enter the string:\n")
    key = input("Enter the character to find in the string:\n")
    if key in ch:
        print("The",key,"is present at the index",ch.find(key))
    else:
        print("The",key,"is not present in the given string.")    