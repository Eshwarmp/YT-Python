text = input("Enter the text here: ")
print("The length of the given text is",len(text))
for i in range(len(text)):
    text.count(text[i])
    print("The number of times the",text[i],"repeating is",text.count(text[i]))
   
