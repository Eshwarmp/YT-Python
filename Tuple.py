# Tuple : It is also a datataype that help us to collect the elements in a ordered 
# manner. Elements are enclosed within the paranthesis and separated by commas.
# Tuples are immutable.

tup = (1,2,22,11,"Tuple")
print(tup)
print(type(tup)) # returns tuple
print(tup[0]) # returns 1 (Asscessing value through index)
put = (12)
print(type(put)) # This statement will give int as the answer as it contains only one
# element, it doesn't get to know whether we are storing one element in paranthesis or
# it is a tuple, So if we wanna return tuple with one element in it then,
get = (12,)# we need to add comma after that element for interpreter to know that it is
# a tuple.
print(type(get))

# tup[2]=99 # We can't able to modify the existing tuple like we did in list since the 
# tuple is immutable.

print("Now onwards slicing:")
print(len(tup))
print("It prints the entire tuple",tup[:])
print(tup[::])
print(tup[:4])
print(tup[:-2])
print(tup[1:5])
print(tup[::2])
print(tup[1::2])

if 22 in tup:
    print("22 is present in Tuple.")
else:
    print("22 is not present in Tuple.")   
    
     
