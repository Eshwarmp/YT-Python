# This formatting helps in string formatting.
letter = "Hey, my name is {} and I am from {}."
name = "Eshwar"
country = "India"
print(letter.format(name,country))

#The above thing can be displayed easily by using f-string
print(f"My name is {name} and I am from {country}.")

#Printing the money
cash = 1000.21
print(f"The amount is \u20B9{round(cash):.2f}.")